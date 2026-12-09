from tklib import *
NO, T = "02", "Founder Conflict"
V = [("Operational competence", "Do they make the business run better?"), ("Complementary skills", "Do they provide capabilities you lack?"),
     ("Decision quality", "Do they improve the quality of major decisions?"), ("Network value", "Do they open doors you cannot open?"),
     ("Challenge value", "Do they challenge your thinking in ways that improve outcomes?"), ("Execution reliability", "Do they follow through consistently?"),
     ("Vision alignment", "Do they understand and share the core mission?")]
D = [("Ego threat", "Do they challenge your authority or expertise?"), ("Communication friction", "Do interactions feel tense or draining?"),
     ("Visibility discomfort", "Do they outperform you in ways that feel threatening?"), ("Challenge discomfort", "Do you avoid their feedback or pushback?"),
     ("Resentment load", "How much unresolved frustration do you carry?"), ("Avoidance behaviour", "How often do you arrange things to reduce contact?"),
     ("Moral labelling", "Have you begun to frame them as “not aligned” or “toxic”?")]
row = lambda a, b: [f"<b>{a}</b><br>{b}", "/10", ""]
PAT = [("Ego–Vision Clash", "The co-founder challenges the founder's decisions often. The founder labels this misalignment.", "The founder cannot tolerate challenge to authority. The discomfort is ego-driven."),
       ("Silent Resentment Loop", "Neither founder speaks directly. Passive aggression grows. Alignment deteriorates.", "Conflict avoidance on both sides. The Proximity Tax accumulates silently."),
       ("Competence Envy", "One founder outperforms the other in a visible domain. Resentment and exclusion follow.", "Status threat sets off ego-defensive restructuring."),
       ("Vision Drift", "Both founders believe they are aligned. Decisions increasingly diverge.", "Misaligned assumptions never audited. No structured alignment system."),
       ("Power Asymmetry", "One founder accumulates informal authority. The other withdraws.", "Governance gaps. No clear decision rights. Emotional capture of structure."),
       ("Righteousness Exit", "One founder exits, labelling the other toxic or misaligned.", "Pyrrhic Avoidance: high value removed, emotional relief chosen over strategic continuity.")]
CONV = [("1. Name the state", "“I want to have an honest conversation about where we are. I am going to say some things that are uncomfortable. I am not here to attack; I am here because this relationship matters.”", "Establishes safety. Signals respect. Reduces defensiveness."),
        ("2. State the observation", "“I have noticed [specific behaviour or pattern]. I want to understand what is driving it from your side.”", "Specific, not global. Behaviour, not character. Opens inquiry."),
        ("3. Name your feeling", "“When that happens, I feel [exact emotion]. I want to be honest that this has been affecting my decision-making.”", "Takes ownership of your own state. Removes blame as the driver."),
        ("4. State the need", "“What I actually need from you is [specific]. Not to feel validated, but to [strategic need].”", "Moves from emotion to operational clarity."),
        ("5. Invite a response", "“Tell me where you are. I want to understand this from your side before we decide what to do.”", "Strategic listening. Prevents a one-sided story."),
        ("6. Agree a structure", "“Can we agree on [a specific arrangement or protocol] going forward? I want to make this relationship work.”", "A governance solution. Reduces recurrence.")]
TRIG = [("The Authority Trigger", "You are activated when someone challenges your decisions, especially in public. You read challenge as disrespect rather than contribution.", "Ego-filtered hiring. Removal of challengers. A culture of compliance."),
        ("The Competence Threat", "You are activated when a partner outperforms you in a visible domain. Their excellence diminishes you rather than strengthening you.", "Restructuring to limit their visibility. Credit taken. Exclusion from key decisions."),
        ("The Validation Deficit", "You need regular acknowledgement and affirmation. Partners who give direct feedback without validation feel cold or hostile.", "Direct communicators leave. Agreeable low performers stay."),
        ("The Vision Sovereignty Trigger", "You cannot tolerate changes to your core vision. Iteration feels like abandonment.", "Innovation stagnates. Co-founders exit. The company drifts from its market."),
        ("The Loyalty Threshold", "You experience neutrality or independence as betrayal. Partners who keep their own judgment feel disloyal.", "A culture of dependence. Loss of strategic counsel. An echo chamber forms.")]
trig_html = "".join(f'<div class="side"><div><b style="font-family:YS;font-weight:400;font-size:11.5pt;color:#0B1238">{a}</b><br>{b}</div><div class="c"><b>What it does to the organisation</b>{c}</div></div>{choice("Does this apply to me?", ["Yes", "Partly", "No"])}' for a, b, c in TRIG)
DOM = ["Product direction", "Hiring decisions", "Capital allocation", "Partnership agreements", "Team culture", "Marketing positioning", "Pricing strategy", "Investor relations"]

P = [cover(NO, T, "Map. Diagnose. Govern.", "A conflict analysis and emotional governance system for the most critical relationship in any early-stage company.", "For founders, operators and co-founder pairs"),
 pg(head("Context", "The founder's proximity problem", "The co-founder relationship is the highest-stakes proximity in any early-stage company. It combines daily operational contact, shared ownership, differing vision, personal ego and existential pressure, all in one relationship."),
    "<p>The Proximity–Value Framework identifies a critical pattern in founder dynamics: when operational friction between founders triggers emotional avoidance, the founder with more power begins restructuring the organisation around their emotional needs rather than its strategic requirements.</p>",
    quote("A founder finds a co-founder who is operationally exceptional but often challenges their vision. The founder labels them “not a culture fit”. Short term: emotional relief. Long term: decision quality declines, blind spots grow, and the company optimises for the founder's ego rather than its performance."),
    "<p>This Toolkit gives founders, operators and co-founder pairs the tools to diagnose, map and govern the emotional dynamics that break partnerships and distort company strategy.</p>",
    '<div class="note"><b>Work on paper or on screen.</b> Print the pages and write by hand, or fill them in a PDF app.</div>'),
 pg(head("Diagnostic tool 1", "Co-Founder Proximity Map", "Map your current co-founder or key operator relationship across the dimensions below. This is not a performance review; it is an audit of the emotional structure of the relationship."),
    qhead("Part A", "Strategic value assessment", True), "<p>Score your co-founder or key partner on each dimension, from 1 (low) to 10 (high).</p>",
    table(["Dimension", "Score", "Notes"], [row(a, b) for a, b in V], ["58%", "14%", ""], total=["Total strategic value", "/70", ""])),
 pg(qhead("Part B", "Proximity discomfort assessment", True), "<p>Score the emotional discomfort this relationship creates, from 1 (minimal) to 10 (extreme).</p>",
    table(["Dimension", "Score", "Notes"], [row(a, b) for a, b in D], ["58%", "14%", ""], total=["Total discomfort", "/70", ""]),
    '<div class="note"><b>If strategic value is above 35 and discomfort is above 35, you are in the Pyrrhic Zone.</b> Do not restructure or exit before completing this whole Toolkit.</div>'),
 pg(head("Diagnostic tool 2", "Conflict pattern analysis", "Identify which conflict pattern is active in your co-founder relationship. Each has a distinct cause, cost and way through."),
    table(["Pattern", "What it looks like", "Root cause"], [[f"<b>{a}</b>", b, c] for a, b, c in PAT], ["24%", "38%", ""]),
    lines(1, "My primary conflict pattern is"), lines(3, "Evidence that supports this diagnosis")),
 pg(head("Operational tool 1", "The difficult conversation", "Most co-founder conflict is never addressed directly. The conversation that could resolve months of tension is avoided because both people fear the discomfort of full transparency. Use this structure to prepare for the conversation and to hold it."),
    quote("The most expensive conversations are the ones that never happen."),
    qhead("Before the conversation", "Prepare alone", True),
    lines(2, "What I am actually feeling about this relationship right now"), lines(2, "What I have been avoiding saying: the thing I have not named directly"),
    lines(2, "What I need from this person that I have not clearly asked for"), lines(2, "What I am genuinely afraid will happen if I say it")),
 pg(qhead("The conversation", "Six phases, each with a purpose", True),
    table(["Phase", "What to say", "Purpose"], [[f"<b>{a}</b>", b, c] for a, b, c in CONV], ["20%", "50%", ""])),
 pg(head("Diagnostic tool 3", "Founder emotional trigger profile", "Every founder has an emotional make-up that creates predictable trigger points in co-founder dynamics. Identify yours."), trig_html),
 pg(head("Operational tool 2", "Operational alignment analysis", "Most co-founder conflict is not about values; it is about unspoken operational expectations. This tool surfaces hidden misalignment before it becomes structural damage."),
    qhead("Decision rights audit", "Who decides what", True), "<p>For each domain, note who decides now, who should decide, and whether this is formally agreed or only assumed.</p>",
    table(["Domain", "Decides now", "Should decide", "Formally agreed?"], [[f"<b>{d}</b>", "", "", ""] for d in DOM], ["25%", "25%", "25%", ""], tall=True)),
 pg(head("Reflection and action", "Founder reflection prompts"),
    qhead("Reflection 1", "The Value Separation Test", True), "<p>Describe your co-founder's strategic contribution to the company without referring to anything about how they make you feel. If you struggle to separate the two, your decision-making has already been emotionally captured.</p>", lines(3),
    qhead("Reflection 2", "The Reversal Question", True), "<p>If your co-founder were the CEO and you were the challenger, would you be labelled “not a culture fit”? What does that answer tell you about whose ego is driving the organisation's structure?</p>", lines(3)),
 pg(qhead("Reflection 3", "The Succession Test", True), "<p>If your co-founder left tomorrow, who would fill the specific functions they perform? What would that cost? Calculate the real number. How does it compare with the cost of the discomfort you are experiencing?</p>", lines(3),
    qhead("Reflection 4", "The Future Version Question", True), "<p>Imagine a version of you five years from now who navigated this conflict well. What did that version of you do that you are resisting now?</p>", lines(3),
    quote("You did not remove friction. You removed challenge. You did not protect your peace. You protected your ego.")),
 pg(head("Commitment", "Thirty-day governance commitment", "Based on this Toolkit, commit to a thirty-day co-founder governance protocol."),
    lines(2, "The specific conflict or tension I am committing to address"), lines(3, "The conversation I will have: who, when, and what I will say"),
    lines(3, "The governance structure I will propose or put in place"), lines(2, "How I will know in thirty days that this has improved")),
 back(NO)]
print(render(NO, T, P, "TK02-FounderConflict-v2.pdf"))
