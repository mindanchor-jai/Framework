"""Proximity OS Toolkit 01 · The Decision Audit, in the Part V brand (To-Do 4.6).
Content as in the original TK1 PDF; only the name (Mind Anchor), the address (mindanchors.com) and the
licence and scope lines are updated. Shared styles: toolkit.css. Output: TK01-DecisionAudit-v2.pdf"""
from weasyprint import HTML
import os
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = "/home/claude/book/fonts"
EMBLEM = "/home/claude/mindanchor-jai.github.io/assets/emblem.svg"
TITLE, NO = "The Decision Audit", "01"

def lines(n=3, label=""):
    lab = f'<p class="ask">{label}</p>' if label else ""
    return lab + f'<div class="write" style="height:{n*9}mm"></div>'
def scale(label, top=10):
    dots = "".join(f"<span>{i}</span>" for i in range(1, top + 1))
    return f'<div class="scale"><b>{label}</b><div class="dots">{dots}</div></div>'

PAGES = []
PAGES.append(f"""
<section class="cover">
  <table class="top"><tr><td><img src="file://{EMBLEM}"></td><td><div class="wm">MIND ANCHOR</div><div class="tag">See the pattern. Choose the path.</div></td></tr></table>
  <div class="mid">
    <div class="kicker">Proximity OS · Toolkit {NO} of 05</div>
    <h1>{TITLE}</h1>
    <p class="motto">Identify. Audit. Reclaim.</p>
    <p class="sub">A self-audit for emotionally distorted decisions, avoidance patterns and ego-triggered judgment, based on the Proximity–Value Decision Framework.</p>
  </div>
  <div class="foot"><span>Toolkit {NO} · Decision Audit</span><span>mindanchors.com</span></div>
</section>""")

PAGES.append("""
<section class="pg">
<div class="eyebrow">How to use this Toolkit</div>
<h2>Before you begin</h2>
<p>This Toolkit is designed to interrupt emotionally activated decision-making before it becomes permanent strategic damage. Use it in any moment when you are considering an exit, a withdrawal, or a significant repositioning decision.</p>
<p>The Proximity–Value Decision Framework rests on one foundational observation:</p>
<blockquote>People do not abandon high-value opportunities because they lack importance. They abandon them because emotional discomfort silently overpowers strategic judgment, and the mind reframes this avoidance as wisdom.</blockquote>
<p>This Toolkit gives you a way to catch that reframing before it costs you.</p>
<h3>When to use it</h3>
<ul class="ticks">
<li>You are considering ending a relationship, partnership or collaboration</li>
<li>You have labelled someone “not a culture fit” or “toxic”</li>
<li>You are avoiding a room, a person or a conversation</li>
<li>You feel a strong pull towards withdrawal, and it feels righteous</li>
<li>You are reviewing a major hiring, partnership or strategic decision</li>
</ul>
<div class="note"><b>Work on paper or on screen.</b> Print the pages and write by hand, or fill them in a PDF app. Keep each completed audit: Question 4 and the 72-Hour Pause ask you to come back to it.</div>
</section>""")

PAGES.append("""
<section class="pg">
<div class="eyebrow">Framework summary</div>
<h2>The Proximity–Value Framework</h2>
<p>The framework sorts decisions into four zones along two axes: <b>Strategic Value</b>, how much this person, opportunity or relationship actually contributes to your goals; and <b>Emotional Discomfort</b>, how much nearness to this person or situation activates ego-threat, discomfort or emotional pain.</p>
<table class="matrix">
<tr><td class="ay" rowspan="2"><span>Strategic value ↑</span></td>
<td class="q"><small>Q2 · Ideal Zone</small><b>High value · Low discomfort</b><span>Scale and maintain</span></td>
<td class="q q4"><small>Q4 · Pyrrhic Zone</small><b>High value · High discomfort</b><span>Separate before deciding</span></td></tr>
<tr><td class="q"><small>Q1 · Neutral Zone</small><b>Low value · Low discomfort</b><span>Ignore or automate</span></td>
<td class="q"><small>Q3 · Toxic Zone</small><b>Low value · High discomfort</b><span>Exit: real boundaries</span></td></tr>
<tr><td></td><td class="ax" colspan="2">Emotional discomfort →</td></tr></table>
<h3>The core insight: the Pyrrhic Zone</h3>
<p>Most strategic self-harm happens in Q4. Here a person or opportunity holds genuine high value, but the emotional proximity is painful enough that the mind reframes leaving as wisdom, boundaries or self-protection. The framework's job is to catch Q4 decisions before they are made from inside emotional activation.</p>
<h3>Key concepts</h3>
<dl class="defs">
<dt>Proximity Tax</dt><dd>The hidden strategic cost of emotional avoidance.</dd>
<dt>Pyrrhic Avoidance</dt><dd>Victories that cost more than remaining would have.</dd>
<dt>Ego-Defensive Risk Switch</dt><dd>The shift from weighing value to minimising threat.</dd>
<dt>Sovereignty Paradox</dt><dd>The avoided person becomes the hidden controller.</dd>
<dt>Weaponised Neutrality</dt><dd>Keeping strategic position despite emotional activation.</dd>
</dl>
</section>""")

PAGES.append(f"""
<section class="pg">
<div class="eyebrow">Core audit</div>
<h2>The five-question Decision Audit</h2>
<p>Before any exit, withdrawal or significant repositioning decision, stop and complete this audit. It takes less than fifteen minutes and can prevent decisions that cost years.</p>
<blockquote>Never make permanent strategic decisions inside temporary emotional activation.</blockquote>
<div class="qhead"><span>Question 1</span>What is the actual strategic value here?</div>
<p>Set aside how the relationship or situation feels right now. Score the objective strategic value of this person, opportunity or relationship.</p>
{scale("Strategic value score")}
{lines(3, "What specific value does this person, situation or opportunity provide?")}
{lines(3, "What would be lost strategically if this ended today?")}
</section>""")

PAGES.append(f"""
<section class="pg">
<div class="qhead"><span>Question 2</span>What specifically is emotionally uncomfortable?</div>
<p>Name the discomfort precisely. Vague discomfort is harder to separate from strategic judgment; precise naming creates distance.</p>
{scale("Discomfort intensity score")}
{lines(2, "The exact emotion I am experiencing (for example: embarrassment, fear of judgment, wounded pride, envy)")}
{lines(3, "What triggered this feeling? What specifically happened?")}
<div class="qhead"><span>Question 3</span>Am I avoiding danger, or avoiding ego discomfort?</div>
<p>This is the most important distinction in the framework. Real danger (manipulation, exploitation, harm) justifies exit. Ego discomfort (embarrassment, wounded pride, a challenge to authority) does not.</p>
<table class="two"><tr><th>Real danger</th><th>Ego discomfort</th></tr>
<tr><td><ul><li>Active manipulation</li><li>Exploitation of trust</li><li>Physical or psychological harm</li><li>Repeated bad-faith behaviour</li></ul></td>
<td><ul><li>They challenge my thinking</li><li>I feel inferior near them</li><li>They do not validate me</li><li>Their presence is uncomfortable</li></ul></td></tr></table>
{lines(3, "Based on the above, what is actually happening here? Be honest.")}
</section>""")

PAGES.append(f"""
<section class="pg">
<div class="qhead"><span>Question 4</span>If the emotional discomfort disappeared, would I still leave?</div>
<p>This is the most clarifying question in the audit. Imagine the emotional pain is entirely gone. Would the strategic case for leaving still exist? If yes, the exit may be valid. If no, the emotion was the driver, not strategy.</p>
<div class="yn"><div><b>Yes: I would still leave</b>This may be a genuine strategic or safety decision. Proceed with care and clarity.</div>
<div class="stop"><b>No: the discomfort is the driver</b>Pause. Do not make this decision now. Complete Question 5 and wait 72 hours.</div></div>
{lines(3, "My honest answer, and the reasoning behind it")}
<div class="qhead"><span>Question 5</span>What is the hidden cost of this avoidance?</div>
<p>Calculate the Proximity Tax: the real strategic cost of exiting or withdrawing from this situation.</p>
<table class="grid"><tr><th>Cost category</th><th>The specific cost here</th><th class="n">Severity</th></tr>
{"".join(f'<tr><td>{c}</td><td></td><td class="n">/10</td></tr>' for c in ["Opportunity cost","Network or access lost","Leverage surrendered","Reputation impact","Knowledge or skill gap","Momentum lost"])}
</table>
{lines(2, "Total Proximity Tax: what is this avoidance actually costing me?")}
</section>""")

TRIG = ["I withdraw when someone challenges my thinking or expertise","I avoid people who do not validate or acknowledge me",
        "I label challenging people “toxic” or “not aligned”","I use therapeutic language (“boundaries”, “peace”) to justify strategic exits",
        "I feel moral superiority when distancing from difficult people","I mistake discomfort for danger",
        "I arrange my environment to avoid specific people","I feel relief after withdrawing and take it as proof of correct judgment"]
PAGES.append(f"""
<section class="pg">
<div class="eyebrow">Self-diagnostic</div>
<h2>Emotional trigger identification</h2>
<p>Before you can separate emotion from strategy, you must name your specific emotional triggers. Rate how strongly each pattern applies to you, from 1 (rarely applies) to 5 (strongly activated).</p>
<table class="grid"><tr><th>Trigger pattern</th><th class="n">Score</th></tr>
{"".join(f'<tr><td>{t}</td><td class="n">/5</td></tr>' for t in TRIG)}
<tr class="tot"><td>Total</td><td class="n">/40</td></tr></table>
<div class="bands"><div><b>8–20</b>Moderate awareness. Triggers are present but manageable.</div><div><b>21–30</b>Significant distortion risk. Audit all major decisions.</div><div><b>31–40</b>High distortion. Coaching or advisory support recommended.</div></div>
</section>""")

PAGES.append(f"""
<section class="pg">
<div class="eyebrow">Decision mapping</div>
<h2>The Proximity–Value Decision Map</h2>
<p>Use this map to plot any current decision or relationship onto the Proximity–Value Matrix. Be precise and honest.</p>
{lines(2, "The decision or situation I am mapping")}
{lines(2, "The person or situation I am considering exiting")}
<div class="qhead small"><span>Step 1</span>Score strategic value</div>
<p>Consider access, leverage, knowledge, performance impact, network and opportunity generation. 1 is negligible; 10 is irreplaceable.</p>
{scale("Strategic value score")}
<div class="qhead small"><span>Step 2</span>Score emotional discomfort</div>
<p>Consider ego threat, wounded pride, fear of judgment and discomfort with their presence. 1 is minimal; 10 is extreme.</p>
{scale("Emotional discomfort score")}
</section>""")

PAGES.append(f"""
<section class="pg">
<div class="qhead small"><span>Step 3</span>Plot your quadrant</div>
<p>From your two scores, find the quadrant this decision falls in.</p>
<table class="grid quad">
<tr><td class="n"><b>Q1</b></td><td><b>Low value, low discomfort.</b> Ignore or automate. Not worth significant attention.</td></tr>
<tr><td class="n"><b>Q2</b></td><td><b>High value, low discomfort.</b> Scale and maintain. Protect this relationship.</td></tr>
<tr><td class="n"><b>Q3</b></td><td><b>Low value, high discomfort.</b> Exit. This is a real boundary.</td></tr>
<tr class="hi"><td class="n"><b>Q4 ★</b></td><td><b>High value, high discomfort: the Pyrrhic Zone.</b> Separate emotion from the decision. Do not exit from inside activation.</td></tr>
</table>
{lines(1, "My quadrant is")}
{lines(4, "My strategic recommendation, based on this audit")}
</section>""")

REF = [("The Relief Audit","Think of the last time you withdrew from a difficult situation and felt relief afterwards. At the time, did you take that relief as confirmation that the decision was correct? Looking back now, was it wisdom or avoidance?"),
       ("The Sovereignty Test","Is there anyone whose existence currently decides your positioning, decisions or movement? Someone you arrange your choices around, even in opposition to them? Name that person. How much control are they actually exercising over your map?"),
       ("The Vocabulary Audit","Have you recently used words like “peace”, “alignment”, “energy”, “toxic” or “boundaries” to justify an exit or withdrawal? Write down the situation. Now rewrite it using only strategic language, with no emotional vocabulary. What does the decision look like now?"),
       ("The Cost Inventory","Think of the most significant withdrawal or exit you made in the last three years. Calculate the honest cost: what opportunities disappeared, what access was lost, what leverage evaporated, which relationships contracted. Write the full invoice.")]
for i in (0, 2):
    PAGES.append('<section class="pg">' + ('<div class="eyebrow">Reflection</div><h2>Deep reflection prompts</h2><p>Use these prompts for journaling, a conversation with someone you trust, or reflection before a decision. They are designed to surface the emotional structure beneath strategic decisions.</p>' if i == 0 else "") +
                 "".join(f'<div class="qhead small"><span>Reflection {i+k+1}</span>{t}</div><p>{p}</p>{lines(6 if i else 5)}' for k, (t, p) in enumerate(REF[i:i+2])) + "</section>")

PAGES.append(f"""
<section class="pg">
<div class="eyebrow">Implementation</div>
<h2>The 72-Hour Pause</h2>
<p>If your audit places you in Q4 (high value, high discomfort), the framework asks for a 72-hour pause before any permanent decision. This is not inaction; it is emotional governance.</p>
<ol class="steps">
<li>Complete the full Decision Audit above.</li>
<li>Write down your current impulse: what you want to do right now.</li>
<li>Set a 72-hour window, and make no permanent moves.</li>
<li>At 72 hours, revisit the audit and score the same questions again.</li>
<li>If the strategic value score stays high and the discomfort score drops: stay and negotiate.</li>
<li>If both stay high: talk it through with a trusted adviser before deciding.</li>
</ol>
{lines(3, "My current impulse: what I want to do right now")}
{lines(3, "My 72-hour commitment: what I will and will not do in this window")}
{lines(1, "My revisit date and time")}
<blockquote>You thought you were avoiding them. You were abandoning yourself.</blockquote>
</section>""")

PAGES.append(f"""
<section class="back">
  <img src="file://{EMBLEM}">
  <div class="wm">MIND ANCHOR</div>
  <div class="tag">See the pattern. Choose the path.</div>
  <div class="set"><div class="kicker">The Proximity OS Toolkit</div>
  <ol><li class="here">The Decision Audit</li><li>Founder Conflict</li><li>Leadership Emotional Governance</li><li>Relationships and Boundaries</li><li>The Proximity Tax Calculator</li></ol>
  <p>The framework is free to read at mindanchors.com/Framework/.</p></div>
  <div class="small">
  <p>This Toolkit is a tool for reflection. Mind Anchor works with patterns of thinking, behaviour, relationships, judgment and systems; it does not provide therapy, diagnosis, or legal or financial advice. If you are in danger or in crisis, contact local emergency services (112 in India) or a crisis line.</p>
  <p>For the personal use of the person who bought it. Please do not share, resell or republish it. © 2026 Mind Anchor, Lucknow, India · mindanchors.com</p></div>
</section>""")

CSS = open(os.path.join(HERE, "toolkit.css")).read().replace("{FONTS}", FONTS).replace("{TITLE}", TITLE).replace("{NO}", NO)
html = f'<html><head><meta charset="utf-8"><title>{TITLE} · Proximity OS Toolkit {NO} · Mind Anchor</title><style>{CSS}</style></head><body>{"".join(PAGES)}</body></html>'
out = os.path.join(HERE, "TK01-DecisionAudit-v2.pdf")
HTML(string=html, base_url="/").write_pdf(out)
print(out)
