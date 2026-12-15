"""Trig identities and symmetry properties (TRG05)."""
import math
from lib import TICK, CROSS, hl, strike, frac, num, table, unit_circle

ID = "TRG05"
TITLE = "Trig identities and symmetry properties"
FOOTER = "Trig functions"

PI = math.pi
import re
def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

SCENES = []
SCENES.append(dict(padtop=150, beats=["Simplify this. One minus cos squared theta, all over sin theta cos theta.", "It looks messy, and a lot of students start crossing out cos terms that can't be cancelled.", "One identity turns it into something simple in two lines. By the end of this video you'll know that identity, the symmetry rules that come with it, and how to prove an identity the way examiners want."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · simplify</div>', None, ""),
  (0, "pen", '<div class="pen huge">' + frac('1 − cos²θ', 'sin θ cos θ') + '</div>', "One minus cos squared", ""),
  (1, "up",  '<div class="sm mr gap">' + strike('cancel the cos terms') + '</div>', "crossing out cos terms", ""),
  (2, "stamp", '<div class="tag">One identity. Two lines.</div>', "One identity", ""),
  (2, "up",  '<div class="big gap">' + hl('sin²θ + cos²θ = 1') + '</div>', "know that identity", ""),]))
SCENES.append(dict(padtop=60, beats=["It comes straight from the unit circle. The point at angle theta is cos theta comma sin theta, and it sits on a circle of radius one.", "Every point on that circle satisfies x squared plus y squared equals one. So sin squared theta, plus cos squared theta, equals one. That's the Pythagorean identity.", "You'll use it rearranged just as often. Sin squared theta equals one minus cos squared theta, and cos squared theta equals one minus sin squared theta.", "And if you divide every term by cos squared theta, you get tan squared theta plus one equals one over cos squared theta. One over cos is called sec, so that's tan squared plus one equals sec squared."],
  label="The Pythagorean identity", right=unit_circle("g1", 600, 560, 0.9, pt_lab="(cos θ, sin θ)"), right_beat=0, right_at="The point at angle theta", els=[
  (0, "up",  '<div class="mono">From the unit circle</div>', None, ""),
  (1, "pen", '<div class="pen big2">x² + y² = 1</div>', "Every point", ""),
  (1, "up",  '<div class="big">' + hl('sin²θ + cos²θ = 1') + '</div>', "So sin squared theta", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">sin²θ = 1 − cos²θ</span></div>', "Sin squared theta equals", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">cos²θ = 1 − sin²θ</span></div>', "and cos squared theta equals", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">tan²θ + 1 = ' + ifr('1', 'cos²θ') + ' = sec²θ</span></div>', "divide every term", ""),]))
SCENES.append(dict(padtop=90, beats=["Next, symmetry. Reflect or rotate the point on the unit circle, and the coordinates only change sign.", "Pi minus theta reflects across the y axis. The y coordinate stays the same, so sin of pi minus theta equals sin theta, and cos of pi minus theta equals negative cos theta.", "Pi plus theta goes to the opposite side of the circle. Both coordinates flip, so sin and cos both change sign.", "And negative theta reflects across the x axis. Sin of negative theta is negative sin theta, but cos of negative theta is just cos theta. Two pi minus theta lands in the same place as negative theta, so it follows the same rule.", "For tan, just divide: tan is sin over cos, so tan of pi minus theta and tan of negative theta are both negative tan theta, and tan of pi plus theta is tan theta."],
  label="Symmetry properties", layout="center", els=[
  (0, "up",  '<div class="mono">Symmetry on the unit circle</div>', None, ""),
  (1, "up",  table([["angle", "sin", "cos", "tan"],
                    ["π − θ", "sin θ", "−cos θ", "−tan θ"],
                    ["π + θ", "−sin θ", "−cos θ", "tan θ"],
                    ["−θ, 2π − θ", "−sin θ", "cos θ", "−tan θ"]]), "Pi minus theta reflects", ""),
  (3, "up",  '<div class="sm gap">' + hl('cos(−θ) = cos θ') + ' &nbsp;·&nbsp; sin(−θ) = −sin θ</div>', "Sin of negative theta", ""),
  (4, "up",  '<div class="sm">tan = sin ÷ cos, so its signs follow</div>', "For tan, just divide", ""),]))
SCENES.append(dict(padtop=150, beats=["One more family: the complementary angles. Two angles that add to pi on two.", "In a right angled triangle, the side opposite one acute angle is adjacent to the other. So sin of pi on two minus theta equals cos theta, and cos of pi on two minus theta equals sin theta.", "That's why sin of pi on three and cos of pi on six are both root three on two. Pi on three and pi on six add to pi on two."],
  label="Complementary angles", layout="center", els=[
  (0, "up",  '<div class="mono">Complementary angles · add to π/2</div>', None, ""),
  (1, "pen", '<div class="pen big2">sin(' + frac('π', '2') + ' − θ) = ' + hl('cos θ') + '</div>', "So sin of pi on two", ""),
  (1, "pen", '<div class="pen big2">cos(' + frac('π', '2') + ' − θ) = ' + hl('sin θ') + '</div>', "and cos of pi on two", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm">sin ' + frac('π', '3') + ' = cos ' + frac('π', '6') + ' = ' + frac('√3', '2') + '</span></div>', "That's why", ""),]))
SCENES.append(dict(padtop=60, beats=["Example one. If sin a equals zero point three, find sin of pi minus a, sin of pi plus a, sin of negative a, and cos of pi on two minus a.", "Sin of pi minus a is the same as sin a. Zero point three.", "Sin of pi plus a flips the sign. Negative zero point three.", "Sin of negative a also flips the sign. Negative zero point three.", "And cos of pi on two minus a is the complement, which is sin a. Zero point three. No calculator, and no need to find a."],
  label="Example 1", layout="center", els=[
  (0, "up",  '<div class="mono">Example 1 · symmetry</div>', None, ""),
  (0, "pen", '<div class="pen big2">sin a = 0.3</div>', "If sin a equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">sin(π − a) = sin a = ' + hl('0.3') + '</span></div>', "Sin of pi minus a", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">sin(π + a) = −sin a = ' + hl('−0.3') + '</span></div>', "Sin of pi plus a", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">sin(−a) = −sin a = ' + hl('−0.3') + '</span></div>', "Sin of negative a", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">cos(' + ifr('π', '2') + ' − a) = sin a = ' + hl('0.3') + '</span></div>', "cos of pi on two minus a", ""),]))
SCENES.append(dict(padtop=60, beats=["Example two. Cos theta equals negative five on thirteen, and theta is between pi on two and pi. Find sin theta and tan theta.", "Use the identity. Sin squared theta equals one minus cos squared theta, which is one minus twenty five on one hundred and sixty nine. That's one hundred and forty four on one hundred and sixty nine.", "So sin theta is plus or minus twelve on thirteen. Theta is in the second quadrant, where sine is positive, so sin theta is twelve on thirteen.", "Tan is sin over cos. Twelve on thirteen, divided by negative five on thirteen, is negative twelve on five."],
  label="Example 2", right=unit_circle("g2", 560, 520, math.acos(-5 / 13), th_lab="θ", pt_lab="(−5/13, 12/13)"), right_beat=2, right_at="second quadrant", els=[
  (0, "up",  '<div class="mono">Example 2 · Pythagorean identity</div>', None, ""),
  (0, "pen", '<div class="pen big2">cos θ = −' + frac('5', '13') + ', &nbsp;' + frac('π', '2') + ' &lt; θ &lt; π</div>', "Cos theta equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">sin²θ = 1 − ' + ifr('25', '169') + ' = ' + ifr('144', '169') + '</span></div>', "one minus twenty five", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">sin θ = ±' + ifr('12', '13') + '</span></div>', "plus or minus", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">Q2, sin positive ⇒ sin θ = ' + hl(ifr('12', '13')) + '</span></div>', "where sine is positive", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">tan θ = ' + ifr('12/13', '−5/13') + ' = ' + hl('−' + ifr('12', '5')) + '</span></div>', "Tan is sin over cos", ""),]))
SCENES.append(dict(padtop=120, beats=["Now back to the opening question. One minus cos squared theta, over sin theta cos theta.", "The top is exactly the rearranged identity. One minus cos squared theta is sin squared theta.", "Now sin squared theta is sin theta times sin theta. One sin theta cancels with the sin theta underneath.", "That leaves sin theta over cos theta, which is tan theta. Two lines, once you spot the identity."],
  label="Back to the hook", layout="center", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (0, "pen", '<div class="pen big2">' + frac('1 − cos²θ', 'sin θ cos θ') + '</div>', "One minus cos squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">= ' + ifr('sin²θ', 'sin θ cos θ') + '</span></div>', "is sin squared theta", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">= ' + ifr('sin θ', 'cos θ') + '</span></div>', "One sin theta cancels", ""),
  (3, "stamp", '<div class="answer">' + hl('= tan θ') + '</div>', "which is tan theta", ""),]))
SCENES.append(dict(padtop=100, beats=["Now, the mistakes that cost marks.", "Mistake one. Dropping the squares. Writing sin theta plus cos theta equals one.", "Try theta equals pi on four. Root two on two plus root two on two is root two, not one. The identity only works with the squares: sin squared theta plus cos squared theta equals one.", "Mistake two. Taking the positive square root without checking the quadrant. If sin theta is three on five and theta is in the second quadrant, writing cos theta equals four on five.", "Cos is negative in the second quadrant. Cos theta is negative four on five. Always check the sign with A S T C."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · dropping the squares</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('sin θ + cos θ = 1') + '</span></div></div>', "Writing sin theta", ""),
  (2, "up",  '<div class="sm">θ = π/4: √2/2 + √2/2 = √2 ≠ 1</div>', "Try theta", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">sin²θ + cos²θ = 1</span></div></div>', "The identity only works", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the sign</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('Q2: cos θ = 4/5') + '</span></div></div>', "writing cos theta", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Q2: cos θ = −4/5</span></div></div>', "Cos theta is negative", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Prove that sin theta over one minus cos theta, equals one plus cos theta, over sin theta.", "Pause the video and have a go first.", "Welcome back. In a proof, start with one side and work until you reach the other. Never move terms across the equals sign. Start with the left hand side.", "Multiply the top and the bottom by one plus cos theta. That's allowed, because it's the same as multiplying by one.", "The bottom becomes one minus cos theta, times one plus cos theta, which is one minus cos squared theta. A difference of two squares.", "And one minus cos squared theta is sin squared theta. So we have sin theta, times one plus cos theta, over sin squared theta.", "Cancel one sin theta. That leaves one plus cos theta, over sin theta, which is the right hand side. So L H S equals R H S, as required."],
  label="Exam-style proof", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Prove that sin θ ⁄ (1 − cos θ) = (1 + cos θ) ⁄ sin θ.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">LHS = ' + ifr('sin θ', '1 − cos θ') + '</span></div>', "Start with the left", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">= ' + ifr('sin θ', '1 − cos θ') + ' × ' + ifr('1 + cos θ', '1 + cos θ') + '</span></div>', "Multiply the top", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">= ' + ifr('sin θ(1 + cos θ)', '1 − cos²θ') + '</span></div>', "The bottom becomes", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">= ' + ifr('sin θ(1 + cos θ)', 'sin²θ') + '</span></div>', "So we have", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">= ' + ifr('1 + cos θ', 'sin θ') + ' = RHS ∴</span><span class="pen ans">' + hl('LHS = RHS') + '</span></div>', "Cancel one sin theta", ""),]))
SCENES.append(dict(padtop=150, beats=["So, in one line. Sin squared theta plus cos squared theta equals one. Pi minus theta, pi plus theta and negative theta only change the sign. And sin of pi on two minus theta is cos theta.", "Next in the playlist is solving trig equations, where these identities do most of the work.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('sin²θ + cos²θ = 1') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">π ± θ, −θ</span><span class="sm">same value, check the sign</span></div>', "only change the sign", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">sin(π/2 − θ)</span><span class="sm">= cos θ</span></div>', "And sin of pi on two", ""),
  (1, "stamp", '<div class="tag gap">Next up: Solving trig equations →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Trig Identities: sin²θ + cos²θ = 1 and Symmetry Rules",
    hook="How to use the trig identity sin²θ + cos²θ = 1 and the symmetry properties sin(π − θ), sin(π + θ), sin(−θ) and sin(π/2 − θ) = cos θ to simplify expressions, find exact values and prove trig identities.",
    chapters=["The simplify question", "The Pythagorean identity", "Symmetry properties", "Complementary angles",
              "Example 1: symmetry", "Example 2: find sin θ and tan θ", "Back to the opening question",
              "Common mistakes that cost marks", "Exam-style proof", "Summary"],
    covered=["The Pythagorean identity sin²θ + cos²θ = 1, and tan²θ + 1 = sec²θ",
             "Symmetry properties for π − θ, π + θ, −θ and 2π − θ",
             "Complementary angles: sin(π/2 − θ) = cos θ",
             "Finding sin θ and tan θ from cos θ and the quadrant",
             "Simplifying expressions and proving identities (LHS = RHS)"],
    assumes="the unit circle and exact values",
    problems=[(4, "If sin a = 0.3, find sin(π − a), sin(π + a), sin(−a) and cos(π/2 − a)."),
              (5, "cos θ = −5/13 and θ is between π/2 and π. Find sin θ and tan θ."),
              (6, "Simplify (1 − cos²θ)/(sin θ cos θ)."),
              (8, "Prove that sin θ/(1 − cos θ) = (1 + cos θ)/sin θ.")],
    tags=["trig identities", "pythagorean identity", "sin^2 + cos^2 = 1", "symmetry properties", "complementary angles",
          "proving trig identities", "simplifying trig expressions", "trigonometric identities", "sin(pi - x)"],
    hashtags=["maths", "trigonometry", "identities"],
)
THUMB = dict(title_a="TRIG", title_b="IDENTITIES", pen="sin²θ + cos²θ = 1",
             head="<span class=\"strike\">MESSY<b></b></span><br><span class=\"hlwrap\">2 LINES.<b></b></span>",
             stamp_big="= 1", stamp_small="Pythag")
SHORTS = [dict(title="Simplify this trig fraction in 2 lines", scenes=[0, 6], caption_hook="Looks messy. It's tan θ in two lines.")]
