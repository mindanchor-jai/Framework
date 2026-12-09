"""Shared parts for the Proximity OS Toolkit PDFs (Part V brand). Used by tk2.py-tk5.py; tk1.py is the approved sample."""
from weasyprint import HTML
import os, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = "/home/claude/book/fonts"
EMBLEM = "/home/claude/mindanchor-jai.github.io/assets/emblem.svg"
SET = ["The Decision Audit", "Founder Conflict", "Leadership Emotional Governance", "Relationships and Boundaries", "The Proximity Tax Calculator"]
e = H.escape

def lines(n=3, label=""):
    return (f'<p class="ask">{label}</p>' if label else "") + f'<div class="write" style="height:{n*9}mm"></div>'

def scale(label, top=10):
    return f'<div class="scale"><b>{label}</b><div class="dots">' + "".join(f"<span>{i}</span>" for i in range(1, top + 1)) + "</div></div>"

def choice(label, options):
    return f'<div class="choice"><b>{label}</b>' + "".join(f"<span>{o}</span>" for o in options) + "</div>"

def head(eyebrow, title, intro=""):
    return f'<div class="eyebrow">{eyebrow}</div><h2>{title}</h2>' + (f"<p>{intro}</p>" if intro else "")

def qhead(kicker, title, small=False):
    return f'<div class="qhead{" small" if small else ""}"><span>{kicker}</span>{title}</div>'

def quote(t):
    return f"<blockquote>{t}</blockquote>"

def table(cols, rows, widths=None, tall=False, total=None):
    """cols: header labels; rows: lists of cells (str). widths: list of css widths. '' cells are writing space."""
    w = widths or [""] * len(cols)
    th = "".join(f'<th style="width:{x}">{c}</th>' if x else f"<th>{c}</th>" for c, x in zip(cols, w))
    body = "".join("<tr" + (' class="tall"' if tall else "") + ">" + "".join(
        f'<td class="{"n" if str(c).startswith("/") else ""}">{c}</td>' for c in r) + "</tr>" for r in rows)
    if total:
        body += '<tr class="tot">' + "".join(f'<td class="{"n" if str(c).startswith("/") else ""}">{c}</td>' for c in total) + "</tr>"
    return f'<table class="grid g{len(cols)}"><tr>{th}</tr>{body}</table>'

def bands(items):
    return '<div class="bands b%d">' % len(items) + "".join(f"<div><b>{a}</b>{b}</div>" for a, b in items) + "</div>"

def two(left_h, left, right_h, right):
    li = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    return f'<table class="two"><tr><th>{left_h}</th><th>{right_h}</th></tr><tr><td>{li(left)}</td><td>{li(right)}</td></tr></table>'

def cover(no, title, motto, sub, audience=""):
    aud = f'<p class="aud">{audience}</p>' if audience else ""
    return f"""<section class="cover">
  <table class="top"><tr><td><img src="file://{EMBLEM}"></td><td><div class="wm">MIND ANCHOR</div><div class="tag">See the pattern. Choose the path.</div></td></tr></table>
  <div class="mid"><div class="kicker">Proximity OS · Toolkit {no} of 05</div><h1>{title}</h1><p class="motto">{motto}</p>{aud}<p class="sub">{sub}</p></div>
  <div class="foot"><span>Toolkit {no} · {title}</span><span>mindanchors.com</span></div></section>"""

def back(no):
    items = "".join(f'<li{" class=\"here\"" if i + 1 == int(no) else ""}>{t}</li>' for i, t in enumerate(SET))
    return f"""<section class="back"><img src="file://{EMBLEM}"><div class="wm">MIND ANCHOR</div><div class="tag">See the pattern. Choose the path.</div>
  <div class="set"><div class="kicker">The Proximity OS Toolkit</div><ol>{items}</ol><p>The framework is free to read at mindanchors.com/Framework/.</p></div>
  <div class="small"><p>This Toolkit is a tool for reflection. Mind Anchor works with patterns of thinking, behaviour, relationships, judgment and systems; it does not provide therapy, diagnosis, or legal or financial advice. If you are in danger or in crisis, contact local emergency services (112 in India) or a crisis line.</p>
  <p>For the personal use of the person who bought it. Please do not share, resell or republish it. © 2026 Mind Anchor, Lucknow, India · mindanchors.com</p></div></section>"""

EXTRA_CSS = """
.cover .aud{font:700 8pt FT;letter-spacing:.16em;text-transform:uppercase;color:#E2B84E;margin:0 0 3mm}
.choice{display:flex;align-items:center;gap:3mm;margin:2mm 0 4mm;font-size:9pt}
.choice b{color:#0B1238;margin-right:2mm}
.choice span{border:.7pt solid #B98A1E;border-radius:4mm;padding:.8mm 4mm;color:#0B1238;font-weight:600;font-size:8.5pt}
table.grid tr.tall td{height:9mm}
table.grid.g2 td:nth-child(2),table.grid.g3 td:nth-child(2),table.grid.g4 td:nth-child(2),table.grid.g5 td:nth-child(2){border-left:.5pt solid #ded5c0;padding-left:3mm}
table.grid td+td{border-left:.5pt solid #ded5c0;padding-left:3mm}
table.grid td.n{white-space:nowrap}
.bands.b4{grid-template-columns:repeat(4,1fr)}
.pattern td:first-child{font-weight:700;color:#0B1238}
.side{display:grid;grid-template-columns:1.2fr 1fr;gap:4mm;border-top:.6pt solid #ded5c0;padding-top:2.5mm;margin-top:3mm;font-size:9.3pt}
.side .c{color:#5a5f73}
.side .c b{color:#B98A1E;font-size:7.5pt;letter-spacing:.12em;text-transform:uppercase;display:block}
.tight .write{margin-bottom:0}
"""

def render(no, title, pages, out):
    css = open(os.path.join(HERE, "toolkit.css")).read().replace("{FONTS}", FONTS).replace("{TITLE}", title).replace("{NO}", no) + EXTRA_CSS
    body = "".join(pages)
    doc = f'<html><head><meta charset="utf-8"><title>{title} · Proximity OS Toolkit {no} · Mind Anchor</title><style>{css}</style></head><body>{body}</body></html>'
    path = os.path.join(HERE, out)
    HTML(string=doc, base_url="/").write_pdf(path)
    return path

def pg(*parts):
    return '<section class="pg">' + "".join(parts) + "</section>"
