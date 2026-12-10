/**
 * Mind Anchor: Toolkit invoices, one click per purchase (Google Apps Script).
 * Lives in the accounting spreadsheet (Drive / Mind Anchor / Finance). Part VI, Chapter VI-9.
 *
 *   Menu  Mind Anchor > Issue a Toolkit invoice…   a form: Razorpay payment ID, date, currency, buyer details
 *         Mind Anchor > Invoice settings…          GSTIN, SAC, GST rate, invoices folder, export note (asked once)
 *
 * Each invoice: the next number in the financial-year series (MA/2627/0001), a PDF saved in the invoices folder
 * (named MA-2627-0001.pdf), a row in the "Invoices" tab (Part VI ledger columns), and, if ticked, an email to the
 * buyer with the PDF attached. Tax numbers live only in this script's settings, never in its code.
 * Razorpay's own receipt stays a payment receipt; this is the one invoice for the payment (Article VI-9.1).
 *
 * Files in the Apps Script project: Invoice.gs (this), InvoiceForm.html, InvoiceSettings.html, InvoiceTemplate.html.
 */
const INV = {
  SITE: 'https://mindanchors.com',
  LOGO_URL: 'https://mindanchors.com/assets/brand/MA-main-logo-horizontal-gold-700.png',
  EMAIL: 'mind.anchor@zohomail.in',
  ADDRESS: ['78/17, Aminabad Road, New Ganesh Ganj,', 'Lucknow, Uttar Pradesh 226018, India'],
  SELLER_STATE: 'Uttar Pradesh', SELLER_STATE_CODE: '09',
  PRICES: { INR: 1500, USD: 40, EUR: 35 },
  SYMBOL: { INR: '₹', USD: '$', EUR: '€' },
  TAB: 'Invoices',
  HEAD: ['Date', 'Invoice number', 'Client', 'Email', 'Track', 'Offer', 'Currency', 'Taxable value', 'GST', 'Total', 'Method', 'Razorpay payment ID', 'PDF']
};
const STATES = { 'Jammu and Kashmir': '01', 'Himachal Pradesh': '02', 'Punjab': '03', 'Chandigarh': '04', 'Uttarakhand': '05', 'Haryana': '06', 'Delhi': '07', 'Rajasthan': '08', 'Uttar Pradesh': '09', 'Bihar': '10', 'Sikkim': '11', 'Arunachal Pradesh': '12', 'Nagaland': '13', 'Manipur': '14', 'Mizoram': '15', 'Tripura': '16', 'Meghalaya': '17', 'Assam': '18', 'West Bengal': '19', 'Jharkhand': '20', 'Odisha': '21', 'Chhattisgarh': '22', 'Madhya Pradesh': '23', 'Gujarat': '24', 'Dadra and Nagar Haveli and Daman and Diu': '26', 'Maharashtra': '27', 'Karnataka': '29', 'Goa': '30', 'Lakshadweep': '31', 'Kerala': '32', 'Tamil Nadu': '33', 'Puducherry': '34', 'Andaman and Nicobar Islands': '35', 'Telangana': '36', 'Andhra Pradesh': '37', 'Ladakh': '38' };

function onOpen() {
  SpreadsheetApp.getUi().createMenu('Mind Anchor')
    .addItem('Issue a Toolkit invoice…', 'showInvoiceForm')
    .addItem('Invoice settings…', 'showInvoiceSettings').addToUi();
}
function showInvoiceForm() {
  if (!settings_().GSTIN) return showInvoiceSettings();
  const t = HtmlService.createTemplateFromFile('InvoiceForm');
  t.states = Object.keys(STATES); t.prices = INV.PRICES;
  SpreadsheetApp.getUi().showModalDialog(t.evaluate().setWidth(460).setHeight(640), 'Issue a Toolkit invoice');
}
function showInvoiceSettings() {
  const t = HtmlService.createTemplateFromFile('InvoiceSettings'); t.s = settings_();
  SpreadsheetApp.getUi().showModalDialog(t.evaluate().setWidth(460).setHeight(560), 'Invoice settings');
}
function settings_() { return PropertiesService.getScriptProperties().getProperties(); }
function saveInvoiceSettings(s) {
  const clean = {};
  ['GSTIN', 'SAC', 'GST_RATE', 'FOLDER_ID', 'EXPORT_NOTE'].forEach(k => clean[k] = String(s[k] || '').trim());
  if (!/^\d{2}[A-Z0-9]{13}$/.test(clean.GSTIN)) throw new Error('The GSTIN should be 15 characters, starting with the state code.');
  if (!(Number(clean.GST_RATE) >= 0)) throw new Error('GST rate: a number, such as 18.');
  DriveApp.getFolderById(clean.FOLDER_ID);   // throws if the folder cannot be opened
  PropertiesService.getScriptProperties().setProperties(clean);
  return 'Saved.';
}

/** Called by the form. f: paymentId, paymentDate (yyyy-mm-dd), currency, amount, name, email, address, state, country, buyerGstin, send */
function issueInvoice(f) {
  const S = settings_();
  if (!/^pay_[A-Za-z0-9]{8,}$/.test(String(f.paymentId).trim())) throw new Error('The Razorpay payment ID starts with pay_.');
  const cur = f.currency, total = round2_(Number(f.amount));
  if (!INV.SYMBOL[cur] || !(total > 0)) throw new Error('Check the currency and amount.');
  if (!String(f.name).trim()) throw new Error('The buyer\'s name is needed.');
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sh = ss.getSheetByName(INV.TAB) || ss.insertSheet(INV.TAB);
  if (sh.getLastRow() === 0) sh.appendRow(INV.HEAD);
  const pid = String(f.paymentId).trim();
  if (sh.getLastRow() > 1 && sh.getRange(2, 12, sh.getLastRow() - 1, 1).getValues().some(r => r[0] === pid))
    throw new Error('An invoice already exists for ' + pid + '. One invoice per payment.');

  const lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    const pdate = new Date(f.paymentDate + 'T12:00:00');
    const fy = pdate.getMonth() >= 3 ? pdate.getFullYear() : pdate.getFullYear() - 1;
    const fyTag = String(fy % 100).padStart(2, '0') + String((fy + 1) % 100).padStart(2, '0');
    const prefix = 'MA/' + fyTag + '/';
    const used = sh.getLastRow() > 1 ? sh.getRange(2, 2, sh.getLastRow() - 1, 1).getValues().map(r => String(r[0])).filter(v => v.indexOf(prefix) === 0) : [];
    const next = used.reduce((m, v) => Math.max(m, Number(v.split('/')[2]) || 0), 0) + 1;
    const no = prefix + String(next).padStart(4, '0');

    // tax
    const rate = Number(S.GST_RATE || 18), sym = INV.SYMBOL[cur];
    const money = v => sym + v.toLocaleString(cur === 'INR' ? 'en-IN' : 'en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    let taxable, taxRows, gst, place, placeLabel, title, sub, note, words;
    if (cur === 'INR') {
      taxable = round2_(total / (1 + rate / 100)); gst = round2_(total - taxable);
      const st = f.state, code = STATES[st];
      if (!code) throw new Error('Choose the buyer\'s state (place of supply).');
      place = st + ' (' + code + ')'; placeLabel = 'Place of supply';
      if (st === INV.SELLER_STATE) {
        const c = round2_(gst / 2), s2 = round2_(gst - c);
        taxRows = row_('Taxable value', money(taxable)) + row_('CGST ' + rate / 2 + '%', money(c)) + row_('SGST ' + rate / 2 + '%', money(s2));
      } else taxRows = row_('Taxable value', money(taxable)) + row_('IGST ' + rate + '%', money(gst));
      title = 'Tax Invoice'; sub = 'ORIGINAL FOR RECIPIENT';
      note = 'Prices include GST. Tax is not payable on reverse charge.';
      words = 'Rupees ' + words_(Math.floor(total), true) + (Math.round((total % 1) * 100) ? ' and ' + words_(Math.round((total % 1) * 100), true) + ' paise' : '') + ' only.';
    } else {
      taxable = total; gst = 0;
      place = String(f.country || '').trim(); placeLabel = 'Country of buyer';
      if (!place) throw new Error('The buyer\'s country is needed for an export invoice.');
      taxRows = row_('IGST 0% (export of services)', money(0));
      title = 'Invoice'; sub = 'EXPORT OF SERVICES';
      note = S.EXPORT_NOTE || 'Export of services.';
      words = (cur === 'USD' ? 'US dollars ' : 'Euros ') + words_(Math.floor(total), false) + (Math.round((total % 1) * 100) ? ' and ' + words_(Math.round((total % 1) * 100), false) + ' cents' : '') + ' only.';
    }
    const esc = s => String(s || '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    const d = dt => Utilities.formatDate(dt, 'Asia/Kolkata', 'd MMM yyyy');
    const logo = 'data:image/png;base64,' + Utilities.base64Encode(UrlFetchApp.fetch(INV.LOGO_URL).getBlob().getBytes());
    const buyerAddr = esc(f.address).replace(/\n/g, '<br>') + (cur === 'INR' ? '' : (f.address ? '<br>' : '') + esc(f.country));
    const fill = {
      LOGO: logo, DOC_TITLE: title, DOC_SUB: sub,
      SELLER_ADDRESS: INV.ADDRESS.join('<br>'), SELLER_ADDRESS_ONELINE: INV.ADDRESS.join(' '),
      SELLER_TAX_LINE: 'GSTIN ' + esc(S.GSTIN) + ' · State code ' + INV.SELLER_STATE_CODE,
      BUYER_NAME: esc(f.name), BUYER_ADDRESS: buyerAddr,
      BUYER_TAX_LINE: f.buyerGstin ? '<br>GSTIN ' + esc(f.buyerGstin) : '', BUYER_EMAIL: esc(f.email),
      INVOICE_NO: no, INVOICE_DATE: d(new Date()), PLACE_LABEL: placeLabel, PLACE: esc(place),
      PAYMENT_ID: esc(pid), PAYMENT_DATE: d(pdate), CODE_HEAD: 'SAC', SAC: esc(S.SAC || ''),
      VALUE_HEAD: cur === 'INR' ? 'Taxable value (₹)' : 'Amount (' + cur + ')',
      TAXABLE: taxable.toLocaleString(cur === 'INR' ? 'en-IN' : 'en-US', { minimumFractionDigits: 2 }),
      TAX_ROWS: taxRows, TOTAL: money(total), WORDS: words, TAX_NOTE: esc(note), SIGNATURE: ''
    };
    let html = HtmlService.createHtmlOutputFromFile('InvoiceTemplate').getContent();
    Object.keys(fill).forEach(k => html = html.split('{{' + k + '}}').join(fill[k]));
    const pdf = Utilities.newBlob(html, 'text/html', 'invoice.html').getAs('application/pdf').setName(no.replace(/\//g, '-') + '.pdf');
    const file = DriveApp.getFolderById(S.FOLDER_ID).createFile(pdf);

    sh.appendRow([new Date(), no, f.name, f.email, 'Toolkit', 'The Proximity OS Toolkit', cur, taxable, gst, total, 'Razorpay', pid, file.getUrl()]);
    SpreadsheetApp.flush();
    let sent = '';
    if (f.send && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(f.email).trim())) {
      MailApp.sendEmail({
        to: String(f.email).trim(), subject: 'Your Mind Anchor invoice ' + no, name: 'Mind Anchor', replyTo: INV.EMAIL,
        body: 'Hello ' + f.name + ',\n\nThank you for buying the Proximity OS Toolkit. Your invoice ' + no + ' is attached.\n\nThe download link is in your Razorpay receipt. If anything does not open, reply to this email.\n\nJai\nMind Anchor · mindanchors.com',
        attachments: [file.getBlob()]
      });
      sent = ' and emailed to ' + f.email;
    }
    return no + ' saved' + sent + '.';
  } finally { lock.releaseLock(); }
}

function row_(a, b) { return '<tr><td>' + a + '</td><td class="r">' + b + '</td></tr>'; }
function round2_(v) { return Math.round(v * 100) / 100; }
function words_(n, indian) {
  const a = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen'];
  const t = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety'];
  const two = x => x < 20 ? a[x] : t[Math.floor(x / 10)] + (x % 10 ? '-' + a[x % 10] : '');
  const three = x => (x >= 100 ? a[Math.floor(x / 100)] + ' hundred' + (x % 100 ? ' ' : '') : '') + (x % 100 || x < 100 ? two(x % 100) : '');
  if (n === 0) return 'zero';
  const parts = [];
  if (indian) {
    [[10000000, 'crore'], [100000, 'lakh'], [1000, 'thousand']].forEach(([v, w]) => { if (n >= v) { parts.push(three(Math.floor(n / v)) + ' ' + w); n %= v; } });
  } else {
    [[1000000000, 'billion'], [1000000, 'million'], [1000, 'thousand']].forEach(([v, w]) => { if (n >= v) { parts.push(three(Math.floor(n / v)) + ' ' + w); n %= v; } });
  }
  if (n) parts.push(three(n));
  return parts.join(' ');
}
