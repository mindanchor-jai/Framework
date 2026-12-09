from tklib import *
NO, T = "03", "Leadership Emotional Governance"
TENS = ["Leader ↔ high performer", "Leader ↔ direct challenger", "High performer ↔ average performer", "Cross-functional friction", "Tension within the leadership team", "Leader ↔ board or investors"]
FILT = ["People tread carefully before giving me bad news", "I hear mostly positive feedback and agreement in team meetings", "High performers who challenge me tend to leave or disengage",
        "I dismiss certain viewpoints before fully hearing them", "I feel more comfortable around team members who agree with me", "Critical feedback is often filtered or softened before it reaches me",
        "I label people who challenge my decisions “negative” or “not aligned”", "I have reorganised teams or reporting lines because of interpersonal discomfort"]
TOL = ["Public challenge to my decisions or strategy", "Being outperformed by a direct report in a visible domain", "Receiving unfiltered negative feedback about my leadership",
       "Sitting in a meeting with someone I am in significant conflict with", "Making decisions without full information or certainty", "Having my authority questioned or bypassed",
       "Negotiating with someone who previously wronged or underestimated me", "Giving performance feedback to a high performer I value"]
STRAT = ["Their output is measurably below the required performance standard", "Their behaviour has had documented negative operational impact", "The role itself is no longer strategically necessary",
         "Their skills do not match the company's current direction", "They have had clear feedback and have not changed"]
EMO = ["They challenge my authority or question my decisions", "I feel uncomfortable or diminished in their presence", "Their communication style is one I find difficult",
       "They have more support from the team than I am comfortable with", "I feel relieved when they are absent"]
box = lambda xs: "".join(f'<tr><td class="n" style="width:10mm;text-align:left">☐</td><td>{x}</td></tr>' for x in xs)

P = [cover(NO, T, "Detect. Govern. Lead.", "A diagnostic system for team tension, emotional filtering, strategic discomfort and personnel decisions.", "For leaders, executives and high-performance teams"),
 pg(head("Leadership context", "The emotionally governed leader", "The most dangerous leadership failure is not incompetence; it is emotional capture. This is when a leader's unexamined triggers quietly shape the organisation's structure, its team dynamics, its hiring and its strategic direction, while the leader believes they are acting rationally."),
    quote("Most toxic systems are not malicious. They are emotionally optimised: built to protect one person's unaddressed wounds at the expense of everyone else's performance."),
    "<p>This Toolkit helps leaders detect emotional filtering in their leadership, diagnose patterns of team tension, and build governance that protects strategic clarity from psychological capture.</p>",
    '<div class="note"><b>Work on paper or on screen.</b> Print the pages and write by hand, or fill them in a PDF app.</div>'),
 pg(head("Diagnostic tool 1", "Team tension analysis", "Identify where tension exists in your team, and why. Tension is not always dysfunction, but unexamined tension always becomes expensive."),
    qhead("Team tension map", "Rate each tension and name its likely source", True),
    table(["Relationship or dynamic", "Tension", "Suspected source"], [[f"<b>{t}</b>", "/10", ""] for t in TENS], ["38%", "14%", ""], tall=True),
    lines(2, "The highest-tension relationship I am currently avoiding"), lines(2, "What addressing it would require from me")),
 pg(head("Diagnostic tool 2", "Emotional filtering detection", "Emotional filtering is when a leader's triggers silently shape what information reaches them, which voices are heard, and who is promoted or removed. Rate how accurately each statement describes your current leadership, from 1 (never true) to 10 (consistently true)."),
    table(["Statement", "Score", "Evidence or notes"], [[f, "/10", ""] for f in FILT], ["54%", "13%", ""], total=["Total", "/80", ""]),
    bands([("0–30", "Low filtering risk."), ("31–55", "Moderate filtering risk."), ("56–80", "High emotional capture.")])),
 pg(qhead("The Shadow Governance Test", "How the organisation actually works, compared with how it is formally structured"),
    lines(2, "What topics are people afraid to raise with me directly?"), lines(2, "Whose departure would I genuinely feel relieved by, and why?"),
    lines(2, "Is there anyone whose presence in a meeting changes the quality of discussion? How?"), lines(2, "When did I last receive feedback that genuinely surprised or challenged me?")),
 pg(head("Diagnostic tool 3", "Strategic discomfort mapping", "Strategic discomfort is the friction that comes from high-value situations which also carry emotional activation. Leaders who cannot tolerate it remove the situations and people that create it, at great cost to the organisation."),
    quote("The leader who can stay in the room has more options than the leader who must leave."),
    "<p>Rate your tolerance for each kind of discomfort, from 1 (very low) to 10 (high).</p>",
    table(["Discomfort", "Tolerance", "Evidence or notes"], [[t, "/10", ""] for t in TOL], ["54%", "13%", ""], total=["Total tolerance", "/80", ""]),
    bands([("60–80", "Strong discomfort governance. Keep building."), ("35–59", "Moderate risk. Work on your lowest-scored dimensions."), ("0–34", "High risk. Significant strategic contraction is likely.")])),
 pg(head("Diagnostic tool 4", "Difficult personnel decisions", "Before any significant personnel decision (promotion, demotion, restructure or termination), complete this analysis to check that the decision is strategically driven, not emotionally captured."),
    '<table class="grid"><tr class="tall"><td style="width:42%"><b>The person this decision involves</b></td><td></td></tr><tr class="tall"><td><b>The decision I am considering</b></td><td></td></tr></table>',
    qhead("Decision driver test", "Tick every statement that accurately describes why you are considering it", True),
    '<table class="grid"><tr><th colspan="2">Strategic drivers: these support the decision</th></tr>' + box(STRAT) + '<tr><th colspan="2" style="padding-top:4mm">Emotional drivers: these should not drive the decision</th></tr>' + box(EMO) + "</table>",
    ),
 pg(qhead("Your assessment", "What is actually driving this decision?"),
    '<div class="note"><b>If only emotional drivers are ticked, stop.</b> The decision needs a thirty-day pause and a review with a trusted adviser before anything is done.</div>',
    lines(6, "My honest assessment of what is actually driving this decision"),
    lines(3, "What I will do in the next thirty days instead of deciding now")),
 pg(head("Leadership prompts", "Executive reflection", "For solo reflection, a conversation with someone you trust, or a leadership team discussion."),
    qhead("Prompt 1", "The Organisational Mirror", True), "<p>If your organisation reflects your own make-up, what does its current structure say about your unresolved triggers? Which roles are overpopulated (agreeable, validating)? Which voices are absent (challenging, direct)?</p>", lines(3),
    qhead("Prompt 2", "The High-Performer Test", True), "<p>Think of the highest-performing person you have ever lost. What was the real reason they left? What would they say about your leadership if asked honestly?</p>", lines(3)),
 pg(qhead("Prompt 3", "The Neutrality Standard", True), "<p>Can you sit in a room with someone you strongly dislike and make an objectively correct decision about their work? If not, what specific emotional activation prevents it, and what would it take to build that capacity?</p>", lines(3),
    qhead("Prompt 4", "The Future Culture Question", True), "<p>Describe the culture you say you want to build. Now describe the culture that actually exists. What is the gap? Who is responsible for it? What emotional make-up created it?</p>", lines(3),
    qhead("Prompt 5", "The Governance Legacy", True), "<p>If you were removed from leadership tomorrow, would the organisation work better or worse? Which systems have you built that protect strategic clarity, and which protect your ego?</p>", lines(3)),
 pg(head("Governance design", "Your leadership governance protocol", "Build the personal protocol that stops your triggers from becoming organisational policy."),
    lines(2, "My top three trigger patterns, from the diagnostics above"), lines(2, "The organisational systems I suspect my triggers have already shaped"),
    lines(2, "The person or group I have been filtering out, whom I need to hear more directly"), lines(2, "One structural governance change I will make in the next thirty days"),
    lines(1, "The person I will invite to give me unfiltered feedback on my leadership"),
    quote("The future belongs to emotionally governable systems.")),
 back(NO)]
print(render(NO, T, P, "TK03-LeadershipGovernance-v2.pdf"))
