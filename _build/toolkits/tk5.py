from tklib import *
NO, T = "05", "The Proximity Tax Calculator"
CATS = [
 ("01", "Opportunity Cost Tax", "Score the opportunity value lost through emotional avoidance. Ask: what did I not access, not pursue or not enter because of who was involved?", [
   ("Declined opportunity", "Said no to a role, project or deal because of who else was involved"), ("Rejected collaboration", "Did not pursue a partnership or alliance because of interpersonal discomfort"),
   ("Avoided industry presence", "Stopped attending events, spaces or circles to avoid someone"), ("Missed introduction", "Did not pursue or accept introductions because of a link to someone triggering"),
   ("Career stagnation", "Did not apply for, pursue or accept positions because of proximity concerns"), ("Business decision distortion", "Made inferior strategic choices to avoid working with or near someone")],
  [("0–20", "Low opportunity cost. Avoidance has not significantly limited access."), ("21–40", "Moderate cost. Specific opportunities have been lost to avoidance."), ("41–60", "High cost. Significant strategic contraction is visible.")],
  "The single most significant opportunity I lost to emotional avoidance"),
 ("02", "Relationship Cost Tax", "Score the network, leverage and access you have given up through emotional withdrawal.", [
   ("Network contraction", "Your circle of access has shrunk through avoidance and exits"), ("Mentor or sponsor loss", "A high-value adviser or sponsor relationship damaged or ended"),
   ("Peer relationship loss", "Peers of strategic value lost through withdrawal or conflict"), ("Influence erosion", "Reputation or influence damaged by how exits were handled"),
   ("Alliance failure", "Important alliances not built or kept because of proximity discomfort"), ("Information loss", "No longer in the rooms where critical information circulates"),
   ("Social capital decay", "Relationships that once brought warm introductions have gone cold")],
  [("0–20", "Network intact. Exits have been selective and low-cost."), ("21–45", "Noticeable erosion. Key relationships compromised by avoidance."), ("46–70", "Significant isolation risk. The network has contracted materially.")],
  "The relationship loss that has cost me the most access or leverage"),
 ("03", "Ego Cost Tax", "Score the compounding cost of choosing ego protection over strategic positioning. This is where the most hidden, and most expensive, costs build up.", [
   ("Decision quality loss", "Major decisions made from an emotional state rather than strategic clarity"), ("Feedback deprivation", "Avoided or removed sources of honest, challenging feedback"),
   ("Blind spot accumulation", "Blind spots growing as challengers are removed"), ("Competitive intelligence loss", "Avoiding rivals means not understanding them"),
   ("Status-over-value decisions", "Chose inferior outcomes to protect status or avoid embarrassment"), ("Emotional energy drain", "Mental bandwidth spent on maintaining avoidance"),
   ("Righteous momentum", "Energy spent on moral justification instead of strategic action")],
  [("0–20", "Ego reasonably governed. Not significantly distorting major decisions."), ("21–45", "Ego is a meaningful distortion. Specific areas need attention."), ("46–70", "High ego capture. Major decisions are being made from protection, not strategy.")],
  "The most expensive ego-protecting decision I have made"),
 ("04", "Withdrawal Consequence Tax", "Score the operational, reputational and relational cost of exits and withdrawals that have already happened.", [
   ("Reputation cost", "Exits or conflicts have damaged how others see your reliability or character"), ("Operational disruption", "Exits created gaps, chaos or damage to operations or projects"),
   ("Bridge burning", "Exits closed doors to people, networks or industries permanently"), ("Momentum loss", "Withdrawals interrupted important progress or trajectories"),
   ("Loyalty signal damage", "A pattern of exits makes others reluctant to invest in you"), ("Unfinished business", "Unresolved exits still create emotional drag or strategic exposure")],
  [("0–20", "Exits have been clean. Consequences minimal."), ("21–35", "Moderate accumulation. Some exits left lasting damage."), ("36–60", "High consequence. The exit pattern is now a liability.")],
  None),
 ("05", "Strategic Range Tax", "Score how far your strategic freedom has contracted: the rooms, possibilities, relationships and territory no longer open to you because of avoidance.", [
   ("Territory contraction", "Places, industries or social spaces now off limits because of who is there"), ("Possibility filtering", "Some kinds of opportunity are dismissed automatically"),
   ("Decision velocity loss", "Decisions are slower because emotional screening comes before strategy"), ("Creative range limitation", "Fewer collaborations, because challenging thinking partners are avoided"),
   ("Reaction dependency", "Choices defined by what you move away from rather than towards"), ("Freedom illusion", "Feeling free while living inside an invisible fence built by avoidance"),
   ("Future option foreclosure", "Avoidance is closing doors that will not easily reopen")],
  [("0–20", "Range largely intact. Freedom of movement preserved."), ("21–45", "Meaningful contraction. Some territory is out of reach."), ("46–70", "Significant containment. Movement is patterned around avoidance.")],
  None)]
MAXS = {"01": 60, "02": 70, "03": 70, "04": 60, "05": 70}

P = [cover(NO, T, "Quantify the cost. Claim back the future.", "Calculate the real cost of emotional avoidance: in opportunity, relationships, ego and strategic range."),
 pg(head("The core concept", "What is the Proximity Tax?", "The Proximity Tax is the hidden strategic cost you pay every time emotional discomfort overrides strategic judgment."),
    "<p>It is not paid in one dramatic decision. It is paid in thousands of small ones: the avoided room, the delayed conversation, the rejected opportunity, the restructured team. Each takes a small toll that accumulates invisibly until the bill is too large to pay.</p>",
    quote("Every avoidance pattern has an invoice attached to it. Most people never open the envelope."),
    "<p>This calculator helps you open the envelope. It has five tax categories, each a domain where emotional avoidance takes a real strategic cost:</p>",
    '<ul class="ticks"><li><b>Opportunity Cost Tax:</b> value lost by turning down opportunities to avoid someone</li><li><b>Relationship Cost Tax:</b> network, leverage and access given up through withdrawal</li><li><b>Ego Cost Tax:</b> the compounding price of protecting status over strategic position</li><li><b>Withdrawal Consequence Tax:</b> the operational and reputational cost of exits</li><li><b>Strategic Range Tax:</b> the shrinking of freedom, possibility and movement over time</li></ul>'),
 pg(head("Instructions", "How to use the calculator", "Use it in one of two modes."),
    '<div class="yn"><div><b>Mode A: one avoidance</b>Focus on one specific person, relationship or decision you have been avoiding. Complete all five categories for that one avoidance and add up the total.</div><div><b>Mode B: whole life</b>Complete the calculator across your life: all patterns, all relationships, all avoidances. This gives a total life Proximity Tax.</div></div>',
    choice("I am assessing:", ["One avoidance", "My whole life"]),
    lines(2, "For one avoidance: the person or situation I am calculating"),
    '<div class="note"><b>Score each line from 0 to 10:</b> 0 means no cost in this area; 10 means a significant, ongoing, measurable cost.</div>')]
for no, name, intro, rows, bnds, ask in CATS:
    parts = [head(f"Tax category {no}", name, intro),
             table(["Cost type", "What it looks like", "Score", "Notes"], [[f"<b>{a}</b>", b, "/10", ""] for a, b in rows], ["24%", "42%", "11%", ""], total=[f"{name} total", "", f"/{MAXS[no]}", ""]),
             bands(bnds)]
    if ask:
        parts.append(lines(2, ask))
    P.append(pg(*parts))
P += [
 pg(head("Total", "Your total Proximity Tax", "Carry each category total across."),
    table(["Tax category", "Maximum", "Your score"], [[f"<b>Tax {no}: {name}</b>", str(MAXS[no]), ""] for no, name, *_ in CATS], ["60%", "18%", ""], tall=True, total=["Total Proximity Tax", "330", "/330"]),
    qhead("What the score means", "Score interpretation", True),
    bands([("0–80", "Low. Patterns present but the cost is manageable. Build governance early."), ("81–165", "Moderate. Meaningful cost building up. Audit your highest categories."),
           ("166–250", "High. Significant strategic and relational damage under way."), ("251–330", "Critical. Full-scale contraction. Emotional governance is now a first priority.")])),
 pg(head("Reclamation plan", "Reducing the Proximity Tax", "A high score is not a verdict; it is a calculation. Every score can be reduced through deliberate emotional governance."),
    quote("Emotional relief is often financially expensive. You just aren't looking at the receipt."),
    lines(3, "My three highest-cost avoidances: the ones generating the largest tax"),
    qhead("Reduction priorities", "What I will do about each", True),
    table(["Avoidance", "Reduction action", "Timeline"], [["", "", ""] for _ in range(4)], ["34%", "46%", ""], tall=True)),
 pg(qhead("The ninety-day commitment", "In the next ninety days, I will take back this territory", True), lines(3),
    lines(2, "The first action I will take in the next seven days"),
    qhead("The Invoice Audit", "The full, honest invoice", True), "<p>What is the total cost of your avoidance, not only strategically but in identity, range and freedom? Write the honest, full invoice.</p>", lines(3),
    qhead("The Reclamation Vision", "If the tax were close to zero", True), "<p>Describe the life, relationships and strategic position that would be possible if your Proximity Tax were reduced to near zero. Which rooms would you be in? Which relationships would exist? What would you be building?</p>", lines(3),
    quote("Emotional relief is real. So is the invoice. The question is which one you read more carefully.")),
 back(NO)]
print(render(NO, T, P, "TK05-ProximityTaxCalculator-v2.pdf"))
