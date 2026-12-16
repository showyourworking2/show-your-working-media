"""The product rule (CAL09)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL09"
TITLE = "The product rule"
FOOTER = "Differential calculus"

PI = math.pi
def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

D = 'dy/dx'
exp, sin, cos, log = math.exp, math.sin, math.cos, math.log

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Differentiate y equals x squared, times sin x.",
    "Lots of students differentiate each part and multiply. Two x, times cos x. It looks neat. It's wrong.",
    "When two functions are multiplied, you need the product rule. Get it right and this is one line. Then we'll use it on exponentials, logs and brackets."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · differentiate</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x² sin x</div>', "Differentiate", ""),
  (1, "pen", '<div class="pen mr big2">' + strike(D + ' = 2x cos x') + '</div>', "Two x, times cos x", ""),
  (1, "stamp", '<div class="tag">Wrong.</div>', "It's wrong.", ""),
  (2, "up",  '<div class="big gap">The ' + hl('product rule') + '</div>', "the product rule", ""),
  (2, "up",  '<div class="mono">One line · then exponentials, logs and brackets</div>', "one line", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Why can't you just multiply the derivatives? Test it on something you already know.",
    "x squared is x times x. The derivative of x squared is two x.",
    "But multiply the derivatives of the two x's, and you get one times one, which is just one. That's not two x.",
    "Each factor changes, and each change matters. Differentiate the first and keep the second. Then keep the first and differentiate the second. Add them.",
    "So the product rule says d by d x of u v equals u dash v, plus u v dash."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Why not multiply the derivatives?</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x² = x × x &nbsp;⇒&nbsp; derivative 2x</span></div>', "The derivative of x squared is two x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + strike('1 × 1 = 1') + ' ≠ 2x</span></div>', "just one", ""),
  (3, "up",  '<div class="sm">first′ × second &nbsp;+&nbsp; first × second′</div>', "Differentiate the first", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('(uv)′ = u′v + uv′') + '</span></div>', "u dash v", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here's how to run it. Name the two factors, u and v.",
    "Write down u dash and v dash.",
    "Then plug into u dash v, plus u v dash.",
    "Last, simplify. Look for a common factor to take out. Exam answers are usually factorised.",
    "Let's do it with x squared times sin x."],
  label="The rule", els=[
  (0, "up",  '<div class="mono">Four quick steps</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">u = ..., &nbsp;v = ...</span></div>', "Name the two factors", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">u′ = ..., &nbsp;v′ = ...</span></div>', "u dash and v dash", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D + ' = u′v + uv′</span></div>', "plug into", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">simplify · factorise</span></div>', "common factor", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Differentiate y equals x cubed, times e to the two x. Then find the gradient at x equals one.",
    "u is x cubed, so u dash is three x squared. v is e to the two x, so v dash is two e to the two x. That two comes from the chain rule.",
    "Plug in. u dash v is three x squared, times e to the two x. Plus u v dash, which is x cubed, times two e to the two x.",
    "Take out the common factor, x squared, times e to the two x. That leaves three plus two x.",
    "At x equals one, that's one, times e squared, times five. Five e squared, about thirty six point nine five."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · power × exponential</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x³ e<sup>2x</sup></div>', "x cubed, times e to the two x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">u = x³, u′ = 3x² &nbsp;·&nbsp; v = e<sup>2x</sup>, v′ = 2e<sup>2x</sup></span></div>', "u is x cubed", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = 3x²e<sup>2x</sup> + 2x³e<sup>2x</sup></span></div>', "Plug in", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D + ' = ' + hl('x²e<sup>2x</sup>(3 + 2x)') + '</span></div>', "Take out the common factor", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">x = 1: 5e² ≈ <b>36.95</b></span></div>', "Five e squared", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Find the stationary point of y equals x natural log x, for x greater than zero, and decide its nature.",
    "u is x, so u dash is one. v is natural log x, so v dash is one over x.",
    "Plug in. One times natural log x, plus x times one over x. The x cancels, so d y by d x equals natural log x, plus one.",
    "Set it to zero. Natural log x equals negative one. So x equals e to the negative one, about zero point three seven.",
    "Then y is one over e, times natural log of one over e, which is negative one over e. About negative zero point three seven.",
    "And natural log x plus one goes from negative to positive here, so it's a minimum."],
  label="Example 2", right=graph("g2", 600, 540, (-0.2, 3), (-0.8, 3.6),
      [(lambda x: x * log(x) if x > 0 else float('nan'), "ink")], points=[(1 / math.e, -1 / math.e)]),
  right_beat=5, right_at="so it's a minimum", els=[
  (0, "up",  '<div class="mono">Example 2 · stationary point of x ln x</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x ln x</div>', "x natural log x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">u = x, u′ = 1 &nbsp;·&nbsp; v = ln x, v′ = ' + ifr('1', 'x') + '</span></div>', "u is x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = ln x + 1</span></div>', "The x cancels", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">ln x = −1 ⇒ x = e⁻¹ ≈ 0.37</span></div>', "x equals e to the negative one", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">y = ' + ifr('1', 'e') + ' × (−1) = −' + ifr('1', 'e') + ' ≈ −0.37</span></div>', "negative one over e", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">' + hl('minimum at (e⁻¹, −e⁻¹)') + '</span></div>', "it's a minimum", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Differentiate y equals x squared, times two x plus one, cubed. Factorise your answer. Then find the gradient at x equals one.",
    "u is x squared, so u dash is two x. v is two x plus one, cubed. The chain rule gives v dash equals three times two x plus one, squared, times two. That's six, times two x plus one, squared.",
    "Plug in. Two x, times two x plus one, cubed. Plus x squared, times six, times two x plus one, squared.",
    "Take out two x, times two x plus one, squared. Inside the bracket you have two x plus one, plus three x.",
    "That's five x plus one. So d y by d x equals two x, times two x plus one, squared, times five x plus one.",
    "At x equals one, that's two, times nine, times six. The gradient is one hundred and eight."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · product with a bracket (chain rule too)</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x²(2x + 1)³</div>', "x squared, times two x plus one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">u′ = 2x &nbsp;·&nbsp; v′ = 6(2x + 1)²</span></div>', "u is x squared", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = 2x(2x + 1)³ + 6x²(2x + 1)²</span></div>', "Plug in", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= 2x(2x + 1)²[(2x + 1) + 3x]</span></div>', "Take out two x", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + D + ' = ' + hl('2x(2x + 1)²(5x + 1)') + '</span></div>', "five x plus one", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">x = 1: 2 × 9 × 6 = <b>108</b></span></div>', "one hundred and eight", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Differentiate y equals x squared, times sin x.",
    "u dash v is two x, times sin x. Plus u v dash, which is x squared, times cos x. So d y by d x equals two x sin x, plus x squared cos x.",
    "Here's proof the wrong answer fails. At x equals pi on two, the wrong answer, two x cos x, gives zero. A flat curve.",
    "But the curve is climbing there. It's about two point two four at one point five, and two point five six at one point six. That's a slope of about three. The right answer gives pi, about three point one four."],
  label="Back to the hook", right=graph("g4", 600, 540, (-0.2, 3.4), (-1, 5),
      [(lambda x: x * x * sin(x), "ink"), (lambda x: PI ** 2 / 4 + PI * (x - PI / 2), "blue")], points=[(PI / 2, PI ** 2 / 4)]),
  right_beat=3, right_at="But the curve is climbing", els=[
  (0, "pen", '<div class="pen huge">y = x² sin x</div>', "x squared, times sin x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + D + ' = ' + hl('2x sin x + x² cos x') + '</span></div>', "So d y by d x", ""),
  (2, "up",  '<div class="res">' + CROSS + '<span class="sm mr">x = π/2: 2x cos x = 0 (flat?)</span></div>', "gives zero", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">slope ≈ 3 · correct: π ≈ 3.14</span></div>', "gives pi", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Multiplying the derivatives. Students differentiate x e to the x, and write one times e to the x.",
    "You need both parts. e to the x, plus x e to the x. That's one plus x, times e to the x.",
    "Mistake two. Forgetting the inside. Students differentiate x sin two x, and write sin two x, plus x cos two x.",
    "The inside is two x, so the derivative of sin two x has a two out the front. The answer is sin two x, plus two x cos two x."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · multiplying the derivatives</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('d/dx (x eˣ) = 1 × eˣ') + '</span></div></div>', "write one times e to the x", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">d/dx (x eˣ) = (1 + x)eˣ</span></div></div>', "one plus x, times e to the x", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · forgetting the inside</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('d/dx (x sin 2x) = sin 2x + x cos 2x') + '</span></div></div>', "write sin two x, plus x cos two x", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">d/dx (x sin 2x) = sin 2x + 2x cos 2x</span></div></div>', "plus two x cos two x", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Find the stationary point of y equals x e to the negative x, and decide its nature.",
    "Pause the video and have a go first.",
    "Welcome back. u is x, u dash is one. v is e to the negative x, v dash is negative e to the negative x.",
    "So d y by d x equals e to the negative x, minus x e to the negative x. That's e to the negative x, times one minus x.",
    "e to the negative x is never zero. So one minus x equals zero, and x equals one. Then y equals one over e, about zero point three seven.",
    "Check the signs. At x equals zero, d y by d x is one, positive. At x equals two, it's negative e to the negative two. Negative.",
    "Positive to negative, so it's a local maximum, at one, one over e."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">y = x e⁻ˣ. Find the stationary point and its nature.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">u = x, u′ = 1 &nbsp;·&nbsp; v = e⁻ˣ, v′ = −e⁻ˣ</span></div>', "Welcome back", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">' + D + ' = e⁻ˣ − xe⁻ˣ = e⁻ˣ(1 − x)</span></div>', "e to the negative x, times one minus x", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">1 − x = 0 ⇒ x = 1, &nbsp;y = ' + ifr('1', 'e') + ' ≈ 0.37</span></div>', "never zero", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">x = 0: positive &nbsp;·&nbsp; x = 2: negative</span></div>', "Check the signs", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('local maximum at (1, ' + ifr('1', 'e') + ')') + '</span></div>', "local maximum", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, the product rule. When two functions are multiplied, d by d x of u v equals u dash v, plus u v dash.",
    "Name u and v. Find u dash and v dash. Plug in. Then factorise. Don't multiply the derivatives, and don't forget the chain rule inside a factor.",
    "Next in the playlist is the quotient rule.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('(uv)′ = u′v + uv′') + '</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">Name</span><span class="sm">u and v</span></div>', "Name u and v", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">Plug in</span><span class="sm">u′v + uv′</span></div>', "Plug in", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">Factorise</span><span class="sm">take out the common factor</span></div>', "factorise", ""),
  (2, "stamp", '<div class="tag gap">Next up: The quotient rule →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="The Product Rule Explained: 3 Examples and Exam Tips",
    hook="How to use the product rule: (uv)' = u'v + uv'. Differentiate x^2 sin x, x^3 e^(2x), x ln x and x^2 (2x+1)^3, find stationary points, factorise your answers, and avoid the mistakes that lose marks.",
    chapters=["The exam question", "Why you can't multiply the derivatives", "The product rule in four steps",
              "Example 1: x³ e^(2x)", "Example 2: stationary point of x ln x", "Example 3: x²(2x + 1)³",
              "Back to the hook: x² sin x", "Common mistakes that cost marks", "Exam-style stationary point question", "Summary"],
    covered=["Why the derivative of a product isn't the product of the derivatives",
             "The product rule (uv)' = u'v + uv'",
             "Product rule with exponentials, logs, trig and brackets",
             "Using the chain rule inside the product rule",
             "Factorising the answer",
             "Finding and classifying a stationary point",
             "The multiplied-derivatives and forgotten-inside mistakes"],
    assumes="the chain rule and the derivatives of e^x, ln x and sin x",
    problems=[(0, "Differentiate y = x² sin x."),
              (3, "Differentiate y = x³ e^(2x) and find the gradient at x = 1."),
              (4, "Find the stationary point of y = x ln x and its nature."),
              (5, "Differentiate y = x²(2x + 1)³ and factorise."),
              (8, "Find the stationary point of y = x e^(−x) and its nature.")],
    tags=["product rule", "product rule differentiation", "product rule calculus", "product rule examples", "differentiate x ln x",
          "differentiate x e^x", "uv rule", "product rule and chain rule", "maths methods calculus", "differentiation rules"],
    hashtags=["maths", "calculus", "productrule"],
)
THUMB = dict(title_a="THE PRODUCT", title_b="RULE", pen="y = x² sin x",
             head="DON'T <span class=\"hlwrap\">MULTIPLY<b></b></span>",
             stamp_big="u′v + uv′", stamp_small="both parts")
SHORTS = [dict(title="Differentiate x² sin x: don't multiply derivatives", scenes=[0, 6],
               caption_hook="x² sin x differentiates to 2x cos x? Wrong.")]
