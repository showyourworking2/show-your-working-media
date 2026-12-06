"""Average vs instantaneous rate of change (CAL01)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num, table

ID = "CAL01"
TITLE = "Average vs instantaneous rate of change"
FOOTER = "Differential calculus"

h = lambda t: 20*t - 5*t*t          # hook: ball height (m) after t s
f1 = lambda x: x*x + 3*x            # example 2
xp = lambda t: t**3 - 6*t           # exam question displacement

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Here's a question that catches out heaps of students. A ball is thrown straight up. Its height is twenty t, minus five t squared, metres after t seconds.",
    "How fast is it going at exactly one second? Most students say fifteen metres per second. That's wrong.",
    "Stick around for the right answer. It's all about the difference between an average rate and an instantaneous rate."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Rates of change · exam favourite</div>', None, ""),
  (0, "pen", '<div class="pen huge">h = 20t − 5t²</div>', "Its height", ""),
  (1, "up",  '<div class="mid">How fast is it going at <span class="mr">t = 1</span>?</div>', "How fast", ""),
  (1, "stamp", '<div class="tag">15 m/s? Wrong.</div>', "That's wrong", ""),
  (2, "up",  '<div class="big gap">' + hl('average') + ' vs ' + hl('instantaneous') + '</div>', "average rate", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Start with something you already know: gradient. Rise over run.",
    "Now pick two points on a curve and join them with a straight line. That line is called a secant, or a chord.",
    "Its gradient is the change in y, divided by the change in x. That's the average rate of change between those two points.",
    "In function notation, it's f of b, minus f of a, all over b minus a."],
  label="The idea",
  right=graph("g1", 640, 560, (0, 4.6), (0, 11), [(lambda x: x*x/2 + 1, "ink"), (lambda x: 2.5*x - 1, "maroon")], points=[(1, 1.5), (4, 9)]),
  right_beat=1, right_at="join them", els=[
  (0, "up",  '<div class="mono">The idea · gradient between two points</div>', None, ""),
  (0, "pen", '<div class="pen huge">gradient = rise ÷ run</div>', "Rise over run", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">secant (chord): joins two points</span></div>', "secant", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">average rate = change in y ÷ change in x</span></div>', "change in y", ""),
  (3, "up",  '<div class="big gap">' + hl(frac('f(b) − f(a)', 'b − a')) + '</div>', "f of b", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "So there are two kinds of rate.",
    "An average rate of change uses two points. It's the gradient of the secant, across a whole interval.",
    "An instantaneous rate of change is the rate at one single point. It's the gradient of the tangent, the line that just touches the curve there.",
    "And every rate has units: the units of y, per unit of x. Metres per second. Litres per minute. Dollars per year.",
    "Average uses two points. Instantaneous uses one. Keep that straight and this whole topic gets easier."],
  label="Two kinds of rate", layout="cards", els=[
  (0, "up",  '<div class="mid">Two kinds of rate</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">Average</div>' + graph("c1", 470, 330, (-0.3, 3.2), (-1, 9.5), [(lambda x: x*x, "ink"), (lambda x: 3*x - 1.25, "maroon")], points=[(0.5, 0.25), (2.5, 6.25)]) + '<div class="pen sm2">secant · two points</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">Instantaneous</div>' + graph("c2", 470, 330, (-0.3, 3.2), (-1, 9.5), [(lambda x: x*x, "ink"), (lambda x: 3*x - 2.25, "blue")], points=[(1.5, 2.25)]) + '<div class="pen sm2">tangent · one point</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">Units</div><div class="unitbox"><div class="pen">y-units per x-unit</div><div class="sm">m/s · L/min · $/year</div></div><div class="pen sm2 mr">always include them</div></div>', None, ""),
  (4, "up",  '<div class="sm">Average: ' + hl('two points') + '. Instantaneous: ' + hl('one point') + '.</div>', "Average uses", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Let's try one from a table. A tank is draining. Here's the volume of water, in litres, every five minutes.",
    "Find the average rate of change of volume over the first ten minutes.",
    "Change in volume first. Three hundred, minus four hundred, is negative one hundred litres.",
    "Change in time. Ten minus zero is ten minutes.",
    "Negative one hundred divided by ten is negative ten. So the rate is negative ten litres per minute.",
    "The negative sign matters. It tells you the volume is going down, by ten litres every minute, on average."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · rate from a table</div>', None, ""),
  (0, "up",  table([["t (min)", "0", "5", "10", "15"], ["V (L)", "400", "340", "300", "280"]]), "Here's the volume", ""),
  (1, "up",  '<div class="sm">Average rate of change, t = 0 to t = 10?</div>', None, ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">ΔV = 300 − 400 = −100 L</span></div>', "Three hundred", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">Δt = 10 − 0 = 10 min</span></div>', None, ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">rate = −100 ÷ 10 = ' + hl('−10 L/min') + '</span></div>', "Negative one hundred", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">negative → the volume is <b>decreasing</b></span></div>', None, ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Next, from a function. Find the average rate of change of f of x equals x squared plus three x, between x equals one and x equals four.",
    "Work out the two function values. f of four is sixteen plus twelve, which is twenty eight.",
    "f of one is one plus three, which is four.",
    "So the average rate is twenty eight minus four, over four minus one. That's twenty four over three, which is eight.",
    "On the graph, that's the gradient of the secant joining the point one, four and the point four, twenty eight."],
  label="Example 2",
  right=graph("g2", 620, 560, (-0.5, 4.8), (-3, 36), [(f1, "ink"), (lambda x: 8*x - 4, "maroon")], points=[(1, 4), (4, 28)]),
  right_beat=4, right_at="On the graph", els=[
  (0, "up",  '<div class="mono">Example 2 · rate from a function</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = x² + 3x</div>', "f of x equals", ""),
  (0, "up",  '<div class="sm">Average rate of change from x = 1 to x = 4</div>', "between x equals one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f(4) = 16 + 12 = 28</span></div>', "f of four", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">f(1) = 1 + 3 = 4</span></div>', None, ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + frac('28 − 4', '4 − 1') + ' = ' + frac('24', '3') + ' = ' + hl('8') + '</span></div>', "twenty eight minus four", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Now back to the ball. We want the speed at exactly one second.",
    "One second is a single instant, so take average rates over smaller and smaller intervals starting at one.",
    "From one to two. h of two is twenty, and h of one is fifteen. Five metres in one second, so five metres per second.",
    "From one to one point one. h of one point one is fifteen point nine five. Zero point nine five metres over zero point one seconds is nine point five metres per second.",
    "Smaller again. Nine point nine five, then nine point nine nine five.",
    "The averages are closing in on ten. So at one second, the ball is rising at ten metres per second. That's the gradient of the tangent.",
    "Fifteen metres per second was just height divided by time. It isn't a rate of change at all."],
  label="Back to the hook",
  right=graph("g3", 600, 540, (-0.2, 3.2), (-2, 24), [(h, "ink"), (lambda t: 10*t + 5, "blue")], points=[(1, 15)], axis="t"),
  right_beat=5, right_at="gradient of the tangent", els=[
  (0, "up",  '<div class="mono">Back to the ball · h = 20t − 5t²</div>', None, ""),
  (1, "up",  '<div class="sm">Average rates over shrinking intervals from t = 1</div>', "smaller and smaller", ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">[1, 2]: h(2) = 20, h(1) = 15 → 5 m/s</span></div>', "From one to two", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">[1, 1.1]: h(1.1) = 15.95 → 0.95 ÷ 0.1 = 9.5 m/s</span></div>', "h of one point one", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">[1, 1.01]: 9.95 · [1, 1.001]: 9.995</span></div>', "Smaller again", ""),
  (5, "stamp", '<div class="answer">' + hl('10 m/s at t = 1') + '</div>', "closing in on ten", ""),
  (6, "up",  '<div class="res s">' + CROSS + '<span class="sm mr">15 ÷ 1 is height ÷ time, not a rate of change</span></div>', None, "hidev"),]))

SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Dividing a single value by the time. Fifteen metres, divided by one second, isn't the speed at one second.",
    "A rate of change needs a change on top and a change on the bottom. Change in height, over change in time.",
    "Mistake two. Mixing up the order when you subtract. Three hundred minus four hundred on top, but zero minus ten underneath, gives positive ten. Wrong sign.",
    "Keep the same order top and bottom. Later value minus earlier value, both times. That gives negative ten litres per minute."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · value ÷ time</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('speed = h ÷ t = 15 ÷ 1') + '</span></div></div>', "Fifteen metres", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">rate = Δh ÷ Δt</span></div></div>', "Change in height", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · subtraction order</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('(300 − 400) ÷ (0 − 10) = 10') + '</span></div></div>', "Three hundred minus", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(300 − 400) ÷ (10 − 0) = −10 L/min</span></div></div>', "Keep the same order", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. A particle's displacement is x equals t cubed minus six t metres, after t seconds. Part a: find the average velocity between t equals one and t equals three. Part b: the tangent at t equals two passes through the points two, negative four and three, two. Find the instantaneous velocity at t equals two.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. x of three is twenty seven minus eighteen, which is nine.",
    "x of one is one minus six, which is negative five.",
    "Average velocity is nine minus negative five, over three minus one. That's fourteen over two, which is seven metres per second.",
    "Part b. Instantaneous means the gradient of the tangent. Rise is two minus negative four, which is six. Run is three minus two, which is one.",
    "So the instantaneous velocity at t equals two is six metres per second.",
    "Notice the two answers are different. Seven is the average over two seconds. Six is the velocity at one instant."],
  label="Exam-style question",
  right=graph("g4", 520, 450, (0, 3.3), (-7, 12), [(xp, "ink"), (lambda t: 6*t - 16, "blue")], points=[(2, -4), (3, 2)], axis="t"),
  right_beat=5, right_at="gradient of the tangent", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">x = t³ − 6t metres after t seconds. (a) Find the average velocity from t = 1 to t = 3. (b) The tangent at t = 2 passes through (2, −4) and (3, 2). Find the instantaneous velocity at t = 2.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">x(3) = 27 − 18 = 9</span></div>', "x of three", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">x(1) = 1 − 6 = −5</span></div>', None, ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">(a) (9 − (−5)) ÷ (3 − 1) = 14 ÷ 2 =</span><span class="pen ans">' + hl('7 m/s') + '</span></div>', "Average velocity", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">(b) (2 − (−4)) ÷ (3 − 2) = 6 ÷ 1</span></div>', "Rise is", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">instantaneous velocity at t = 2:</span><span class="pen ans">' + hl('6 m/s') + '</span></div>', None, ""),
  (7, "up",  '<div class="res s">' + TICK + '<span class="sm">average over [1, 3] ≠ velocity at t = 2</span></div>', "Notice", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, rates of change in one line. Average rate is the gradient of a secant, f of b minus f of a, over b minus a. Instantaneous rate is the gradient of the tangent at one point. And always give the units.",
    "Next in the playlist is the derivative from first principles, where shrinking that interval becomes an exact formula.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">Average</span><span class="sm">secant: ' + frac('f(b) − f(a)', 'b − a') + '</span></div>', "Average rate", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Instant</span><span class="sm">gradient of the tangent</span></div>', "Instantaneous rate", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">Units</span><span class="sm">y-units per x-unit</span></div>', "always give the units", ""),
  (1, "stamp", '<div class="tag gap">Next up: The derivative from first principles →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Rate of Change: Average vs Instantaneous in 4 Examples",
    hook="How to find the average rate of change (the gradient of a secant, f(b) − f(a) over b − a) from a table, a graph or a function, and how the instantaneous rate of change is the gradient of the tangent at one point. Includes units, signs and an exam-style velocity question.",
    chapters=["The exam question", "Average rate of change: gradient of a secant", "Average vs instantaneous rate",
              "Example 1: rate from a table", "Example 2: rate from a function", "Back to the ball: shrinking the interval",
              "Common mistakes that cost marks", "Exam-style velocity question", "Summary"],
    covered=["Average rate of change as the gradient of a secant (chord): (f(b) − f(a)) / (b − a)",
             "Instantaneous rate of change as the gradient of the tangent at a point",
             "Finding rates from tables, graphs and functions, with units",
             "Estimating an instantaneous rate by shrinking the interval",
             "Average velocity vs instantaneous velocity"],
    assumes="gradient of a straight line and function notation",
    problems=[(3, "A tank holds 400 L at t = 0 and 300 L at t = 10 min. Find the average rate of change of volume."),
              (4, "Find the average rate of change of f(x) = x² + 3x between x = 1 and x = 4."),
              (5, "A ball's height is h = 20t − 5t² m. How fast is it rising at t = 1 s?"),
              (7, "x = t³ − 6t. Find the average velocity from t = 1 to t = 3, and the instantaneous velocity at t = 2 from the tangent.")],
    tags=["average rate of change", "instantaneous rate of change", "rate of change", "secant gradient", "gradient of a chord",
          "gradient of a tangent", "average velocity", "instantaneous velocity", "introduction to differentiation", "maths methods calculus"],
    hashtags=["maths", "calculus", "rateofchange"],
)
THUMB = dict(title_a="RATE OF", title_b="CHANGE", pen="h = 20t − 5t²",
             head="NOT <span class=\"strike\">15<b></b></span> <span class=\"hlwrap\">m/s<b></b></span>",
             stamp_big="Δy/Δx", stamp_small="secant")
SHORTS = [dict(title="How fast is the ball at 1 second? (Not 15 m/s)", scenes=[0, 5],
               caption_hook="15 m/s? Wrong. Here's the real speed.")]
