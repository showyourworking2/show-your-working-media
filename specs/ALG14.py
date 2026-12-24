"""Practical formulas: speed, stopping distance, BAC and dosages (ALG14)."""
from lib import TICK, CROSS, hl, strike, num, table

ID = "ALG14"
TITLE = "Practical formulas: speed, stopping distance, BAC and dosages"
FOOTER = "Algebra"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)

# values used on screen (checked in work/ALG14/check.py)
V, TR = 72, 1.5            # km/h, reaction time in seconds
def stop(v, t): return v / 3.6 * t, v * v / 170

SCENES = []
SCENES.append(dict(padtop=80, beats=[
    "You're driving at seventy two kilometres an hour. A dog runs onto the road. How far do you travel before the car stops?",
    "Some people only count the braking. That misses about half the distance.",
    "By the end of this video you'll get this one right, plus the other formulas that come with it: speed, blood alcohol and medicine doses."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Algebra · practical formulas</div>', None, ""),
  (0, "pen", P("72 km/h: stopped in ? m"), "How far do you travel", ""),
  (1, "stamp", '<div class="tag">Braking is only half.</div>', "misses about half", ""),
  (2, "up",  '<div class="sm gap">speed · stopping distance · BAC · dosages</div>', "the other formulas", ""),]))
SCENES.append(dict(padtop=50, beats=[
    "Start with speed. Distance equals speed times time. Rearranged, speed is distance over time, and time is distance over speed.",
    "Say you drive two hundred and ten kilometres in two hours thirty minutes. Thirty minutes is half an hour, so the time is two point five hours.",
    "Speed is two hundred and ten divided by two point five, which is eighty four kilometres an hour.",
    "To change kilometres an hour into metres a second, divide by three point six. Seventy two divided by three point six is twenty metres a second."],
  label="Speed, distance, time", els=[
  (0, "up",  '<div class="mono">Speed · distance · time</div>', None, ""),
  (0, "pen", L(1, hl("D = S × T") + " · S = D ÷ T · T = D ÷ S"), "Distance equals speed", ""),
  (1, "pen", L(2, "2 h 30 min = 2.5 h"), "Thirty minutes is half", ""),
  (2, "pen", L(3, "S = 210 ÷ 2.5 = 84 km/h"), "Speed is two hundred", ""),
  (3, "pen", L(4, "km/h ÷ 3.6 = m/s · 72 ÷ 3.6 = 20 m/s"), "To change kilometres", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Stopping distance has two parts. Reaction distance is how far you travel before your foot reaches the brake. Braking distance is how far you travel while braking.",
    "Stopping distance equals reaction distance plus braking distance.",
    "Reaction distance is speed in metres a second times reaction time in seconds.",
    "Braking distance comes from a formula the question gives you. Here, it's the speed in kilometres an hour, squared, over one hundred and seventy."],
  label="Stopping distance", els=[
  (0, "up",  '<div class="mono">Two parts</div>', None, ""),
  (1, "pen", L(1, hl("stopping = reaction + braking")), "Stopping distance equals", ""),
  (2, "pen", L(2, "reaction = speed (m/s) × time (s)"), "Reaction distance is speed", ""),
  (3, "pen", L(3, "braking = V² ÷ 170 (V in km/h, given)"), "Here, it's the speed", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Back to the dog on the road. Seventy two kilometres an hour, with a reaction time of one point five seconds.",
    "Reaction distance. Twenty metres a second times one point five seconds is thirty metres.",
    "Braking distance. Seventy two squared is five thousand one hundred and eighty four. Divide by one hundred and seventy to get thirty point five metres.",
    "Add them. Thirty plus thirty point five is sixty point five metres. About half of that happens before you even touch the brake."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">V = 72 km/h · reaction time 1.5 s</div>', None, ""),
  (1, "pen", L(1, "reaction = 20 × 1.5 = 30 m"), "Twenty metres a second", ""),
  (2, "pen", L(2, "braking = 72² ÷ 170 = 30.5 m"), "Seventy two squared", ""),
  (3, "pen", L(3, "stopping = 30 + 30.5 = " + hl("60.5 m")), "Add them", ""),
  (3, "stamp", '<div class="answer">' + hl('half before braking') + '</div>', "About half", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Next, blood alcohol content, or B A C. N is the number of standard drinks, H is the hours spent drinking, and M is body mass in kilograms.",
    "For males, B A C is ten N minus seven point five H, all over six point eight M. For females, the bottom is five point five M.",
    "A male, eighty kilograms, has four standard drinks over three hours. The top is forty minus twenty two point five, which is seventeen point five. The bottom is five hundred and forty four. So B A C is about zero point zero three two.",
    "Time for it to reach zero is B A C divided by zero point zero one five. That's about two point one hours.",
    "These are estimates only. Real people vary a lot, so never use a formula to decide whether it's safe to drive."],
  label="Blood alcohol content", els=[
  (0, "up",  '<div class="mono">BAC · N drinks, H hours, M kg</div>', None, ""),
  (1, "pen", L(1, "male: (10N − 7.5H) ÷ (6.8M)"), "For males", ""),
  (1, "pen", L(2, "female: (10N − 7.5H) ÷ (5.5M)"), "For females", ""),
  (2, "pen", L(3, "(40 − 22.5) ÷ 544 ≈ " + hl("0.032")), "The top is forty", ""),
  (3, "pen", L(4, "hours to zero = 0.032 ÷ 0.015 ≈ 2.1"), "Time for it", ""),
  (4, "up",  '<div class="sm gap">an estimate only: never a test of whether to drive</div>', "estimates only", ""),]))
SCENES.append(dict(padtop=50, beats=[
    "Last, medicine doses. These rules turn an adult dose into a child's dose, and the question tells you which to use.",
    "Fried's rule is for infants. Age in months, times the adult dose, over one hundred and fifty.",
    "Young's rule uses age in years. Age times the adult dose, over age plus twelve.",
    "Clark's rule uses mass. Mass in kilograms times the adult dose, over seventy.",
    "For an eight year old, with an adult dose of six hundred milligrams, Young's rule gives eight times six hundred over twenty, which is two hundred and forty milligrams.",
    "This is for exam questions. For real medicine, follow the label or ask a pharmacist."],
  label="Dosage rules", els=[
  (0, "up",  '<div class="mono">Child dose from adult dose</div>', None, ""),
  (1, "pen", L(1, "Fried: months × adult ÷ 150"), "Age in months", ""),
  (2, "pen", L(2, "Young: age × adult ÷ (age + 12)"), "Age times the adult", ""),
  (3, "pen", L(3, "Clark: kg × adult ÷ 70"), "Mass in kilograms", ""),
  (4, "pen", L(4, "Young: 8 × 600 ÷ 20 = " + hl("240 mg")), "Young's rule gives", ""),
  (5, "up",  '<div class="sm gap">exam practice only: real doses come from the label or a pharmacist</div>', "For real medicine", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Working out reaction distance as seventy two times one point five.",
    "That mixes kilometres an hour with seconds. Convert first: twenty times one point five is thirty metres.",
    "Mistake two. Writing two hours thirty minutes as two point three hours.",
    "An hour has sixty minutes, so thirty minutes is point five. The time is two point five hours."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · units</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('72 × 1.5 = 108 m') + '</span></div></div>', "Working out reaction", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">20 × 1.5 = 30 m</span></div></div>', "Convert first", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · time</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('2 h 30 min = 2.3 h') + '</span></div></div>', "Writing two hours", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">2 h 30 min = 2.5 h</span></div></div>', "thirty minutes is point five", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question. A car travels at ninety kilometres an hour. The reaction time is two seconds, and braking distance in metres is V squared over one hundred and seventy. A fallen tree is ninety metres ahead. Does the car stop in time?",
    "Pause the video and have a go first.",
    "Welcome back. Ninety divided by three point six is twenty five metres a second. Reaction distance is twenty five times two, which is fifty metres.",
    "Braking distance is eight thousand one hundred over one hundred and seventy, about forty seven point six metres.",
    "The total is ninety seven point six metres. That's more than ninety, so no, the car doesn't stop in time. It needs seven point six metres more than it has."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">90 km/h, reaction time 2 s, braking distance V² ÷ 170. A tree is 90 m ahead. Does the car stop in time?</span></div>', None, ""),
  (2, "pen", L(1, "90 ÷ 3.6 = 25 m/s · reaction = 50 m", "wl s"), "Ninety divided", ""),
  (3, "pen", L(2, "braking = 8100 ÷ 170 ≈ 47.6 m", "wl s"), "Braking distance is", ""),
  (4, "pen", L(3, "total ≈ 97.6 m, more than 90", "wl s"), "The total is", ""),
  (4, "stamp", '<div class="answer">' + hl('No: 7.6 m too far') + '</div>', "doesn't stop in time", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, three things. Match your units before you substitute. Stopping distance is reaction plus braking. And for B A C and dosage formulas, pick the right one and substitute carefully.",
    "Next up in the playlist is exponential models, where quantities grow or shrink by the same factor again and again.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">units</span><span class="sm">match them first</span></div>', "Match your units", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">stopping</span><span class="sm">reaction + braking</span></div>', "Stopping distance is", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">BAC · dose</span><span class="sm">right formula, careful substitution</span></div>', "dosage formulas", ""),
  (1, "stamp", '<div class="tag gap">Next up: Exponential models →</div>', None, ""),]))

YT = dict(
    title="Stopping Distance, BAC and Dosages: 4 Formulas",
    hook="How to use practical formulas: distance speed time, stopping distance with reaction and braking distance, blood alcohol content (BAC) and child dosage rules.",
    chapters=["How far before the car stops?", "Speed, distance and time", "Stopping distance", "Back to the hook: 60.5 metres",
              "Blood alcohol content", "Dosage rules", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Distance, speed and time, with unit changes",
             "Reaction, braking and stopping distance",
             "The blood alcohol content formulas",
             "Fried's, Young's and Clark's dosage rules"],
    assumes="substituting into formulas",
    problems=[(0, "At 72 km/h, how far does a car travel before it stops?"),
              (7, "At 90 km/h, can the car stop before a tree 90 m ahead?")],
    tags=["stopping distance formula", "reaction distance", "braking distance", "blood alcohol content formula", "BAC formula maths",
          "youngs rule dosage", "distance speed time", "maths standard", "practical formulas"],
    hashtags=["maths", "mathsstandard", "algebra"],
)
THUMB = dict(title_a="STOPPING ", title_b="DISTANCE", pen="72 km/h → ? m",
             head='BRAKING IS <span class="hlwrap">HALF<b></b></span>',
             stamp_big="60", stamp_small="metres")
SHORTS = [dict(title="How far before you actually stop?", scenes=[0, 3],
               caption_hook="Half the distance is gone before you brake.")]
