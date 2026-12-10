# Toolkit invoices (one click per purchase)

Google Apps Script for the accounting spreadsheet (Drive › Mind Anchor › Finance). Part VI, Chapter VI-9.

1. Open the accounting spreadsheet › Extensions › Apps Script.
2. Add four files with these exact names and paste each: `Invoice.gs` (Script), `InvoiceForm.html`, `InvoiceSettings.html`, `InvoiceTemplate.html` (HTML). Save.
3. Reload the spreadsheet: a **Mind Anchor** menu appears. Choose **Invoice settings…**, allow the permissions, and enter the GSTIN, SAC, GST rate, the Finance › Invoices folder ID and the export note (the last two as the CA confirms).
4. After each Toolkit sale: **Mind Anchor › Issue a Toolkit invoice…**, fill in the payment from Razorpay, **Issue invoice**.

The GSTIN and other numbers are kept only in the script's settings, never in this code.
