"""Linear models in context (ALG04)."""
from lib import plot, TICK, CROSS, hl, strike, frac, num

ID = "ALG04"
TITLE = "Linear models in context"
FOOTER = "Algebra & linear"

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "A candle is twenty four centimetres tall, and it burns down one point five centimetres every hour. How tall is it after twenty hours?",
    "Put twenty into the equation and you get negative six centimetres. A candle with a negative height. The algebra is fine, but the answer is nonsense.",
    "By the end of this video you'll build a linear model, explain what its numbers mean, and know exactly when to stop trusting it."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Linear models · spot the problem</div>', None, ""),
  (0, "pen", '<div class="pen huge">H = 24 − 1.5t</div>', "it burns down", ""),
  (0, "up",  '<div class="mid">How tall after 20 hours?</div>', "How tall is it", ""),
  (1, "stamp", '<div class="tag">−6 cm?!</div>', "negative six centimetres", ""),
  (2, "up",  '<div class="big gap">' + hl('when to trust it') + '</div>', "know exactly when", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "A linear model is just a straight line, y equals m x plus c, used to describe something real.",
    "Here's a taxi fare. C equals two point five d, plus four point two. C is the cost in dollars, and d is the distance in kilometres.",
    "The four point two is the intercept. It's the cost when the distance is zero. So there's a fixed fee of four dollars twenty before you've gone anywhere.",
    "The two point five is the gradient. It's how much the cost goes up for each extra kilometre. Two dollars fifty per kilometre.",
    "So here's the pattern. The intercept is the starting value. The gradient is the rate, and a rate always has units, something per something."],
  label="The idea: what the numbers mean", right=plot("g1", 620, 540, (0, 10), (0, 32), lines=[(lambda d: 2.5*d + 4.2, "ink", 0, 10)], points=[(0, 4.2)], xt=(0, 2, 4, 6, 8, 10), yt=(0, 10, 20, 30), xlab="distance d (km)", ylab="cost C ($)"), right_beat=1, right_at="C is the cost", els=[
  (0, "up",  '<div class="mono">A line that describes something real</div>', None, ""),
  (1, "pen", '<div class="pen big2">C = 2.5d + 4.2</div>', "C equals two point five", ""),
  (2, "pen", '<div class="wl"><span class="pen">4.2 → $4.20 fixed fee (d = 0)</span></div>', "a fixed fee", ""),
  (3, "pen", '<div class="wl"><span class="pen">2.5 → $2.50 per km</span></div>', "Two dollars fifty", ""),
  (4, "up",  '<div class="sm gap">intercept = ' + hl('starting value') + '</div>', "The intercept is", ""),
  (4, "up",  '<div class="sm">gradient = ' + hl('rate, with units') + '</div>', "The gradient is the rate", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Let's use that taxi model. Part a. What does a twelve kilometre trip cost?",
    "Substitute twelve for d. Two point five times twelve is thirty. Add four point two, and it's thirty four dollars twenty.",
    "Part b. The fare was twenty four dollars twenty. How far was the trip?",
    "This time you know C, so put it in and solve. Twenty four point two equals two point five d, plus four point two.",
    "Subtract four point two to get twenty. Divide by two point five, and d is eight. The trip was eight kilometres."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · C = 2.5d + 4.2</div>', None, ""),
  (0, "up",  '<div class="sm">a) Cost of a 12 km trip</div>', "What does a twelve", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">C = 2.5 × 12 + 4.2 = ' + hl('$34.20') + '</span></div>', "Substitute twelve", ""),
  (2, "up",  '<div class="sm gap">b) Distance for a $24.20 fare</div>', "The fare was", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">24.2 = 2.5d + 4.2</span></div>', "Twenty four point two equals", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">2.5d = 20 → d = ' + hl('8 km') + '</span></div>', "Subtract four point two", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Now let's build a model from data. A pool is being filled at a steady rate. After two hours the water is fifty centimetres deep. After five hours it's ninety five.",
    "Steady rate means linear. The gradient is the change in depth over the change in time. Forty five over three, which is fifteen.",
    "In words, the depth goes up fifteen centimetres per hour.",
    "Now find c. Use the point two, fifty. Fifty equals fifteen times two, plus c. So c is twenty.",
    "The model is D equals fifteen t, plus twenty, with D in centimetres and t in hours. And twenty means the pool already had twenty centimetres of water in it at the start."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · build the model</div>', None, ""),
  (0, "up",  '<div class="sm">2 h → 50 cm deep &nbsp;·&nbsp; 5 h → 95 cm deep</div>', "After two hours", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">m = ' + frac('95 − 50', '5 − 2') + ' = ' + frac('45', '3') + ' = 15 cm per hour</span></div>', "Forty five over three", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">50 = 15 × 2 + c → c = 20</span></div>', "Fifty equals", ""),
  (4, "stamp", '<div class="answer">' + hl('D = 15t + 20') + '</div>', "The model is", ""),
  (4, "up",  '<div class="sm">20 cm of water already there at t = 0</div>', "twenty means", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "How far can you trust that model? The measurements were taken between two hours and five hours.",
    "Predicting inside that range is called interpolation. At four hours, fifteen times four plus twenty is eighty centimetres. That's a sensible prediction.",
    "Predicting outside the range is called extrapolation. At twelve hours the model says two hundred centimetres.",
    "But this pool is only one hundred and forty centimetres deep. Fifteen t plus twenty equals one hundred and forty when t is eight. After eight hours it's full, and the model stops working.",
    "So extrapolation can be unreliable, because you're assuming the same pattern keeps going."],
  label="Interpolation vs extrapolation", right=plot("g2", 620, 560, (0, 13), (0, 220), lines=[(lambda t: 15*t + 20, "blue", 0, 13)], points=[(2, 50), (5, 95)], out_pts=[(12, 200)], xt=(0, 2, 5, 8, 12), yt=(0, 50, 100, 150, 200), xlab="time t (hours)", ylab="depth D (cm)", band=(2, 5)), right_beat=0, right_at="The measurements", els=[
  (0, "up",  '<div class="mono">D = 15t + 20 · data from 2 h to 5 h</div>', None, ""),
  (1, "up",  '<div class="sm">' + hl('Interpolation') + ': inside the data</div>', "Predicting inside", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">t = 4: 15 × 4 + 20 = 80 cm</span></div>', "At four hours", ""),
  (2, "up",  '<div class="sm mr gap">Extrapolation: outside the data</div>', "Predicting outside", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen mr">t = 12: 15 × 12 + 20 = 200 cm?</span></div>', "At twelve hours", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">full: 15t + 20 = 140 → t = 8</span></div>', "Fifteen t plus twenty equals", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Back to the candle. H equals twenty four minus one point five t.",
    "The twenty four is the starting height. The gradient is negative one point five, so it loses one point five centimetres per hour.",
    "When does it run out? Set H to zero. One point five t equals twenty four, so t is sixteen hours.",
    "After sixteen hours there's no candle left. So the model only makes sense from t equals zero to t equals sixteen, and at twenty hours the real height is zero, not negative six."],
  label="Back to the hook", right=plot("g3", 600, 520, (0, 20), (0, 26), lines=[(lambda t: 24 - 1.5*t, "maroon", 0, 16)], points=[(0, 24), (16, 0)], xt=(0, 4, 8, 12, 16, 20), yt=(0, 12, 24), xlab="time t (hours)", ylab="height H (cm)"), right_beat=2, right_at="so t is sixteen", els=[
  (0, "up",  '<div class="mono">Back to the hook · the candle</div>', None, ""),
  (0, "pen", '<div class="pen big2">H = 24 − 1.5t</div>', "H equals twenty four", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">24 cm at first, −1.5 cm per hour</span></div>', "The twenty four", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">0 = 24 − 1.5t → t = 16</span></div>', "Set H to zero", ""),
  (3, "stamp", '<div class="answer">' + hl('0 ≤ t ≤ 16') + '</div>', "from t equals zero", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Describing the gradient without a rate. For the taxi, students write, the gradient means the cost is two dollars fifty.",
    "Say what goes up, by how much, and per what. The cost increases by two dollars fifty for each extra kilometre.",
    "Mistake two. Using the wrong units. For a trip of eight hundred metres, students substitute eight hundred, and get a fare of over two thousand dollars.",
    "The model uses kilometres. Eight hundred metres is nought point eight kilometres, and the fare is six dollars twenty."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · gradient with no rate</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('“the cost is $2.50”') + '</span></div></div>', "the cost is two dollars fifty", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">cost increases by $2.50 for each extra km</span></div></div>', "The cost increases", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · 800 m trip, d in km</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('2.5 × 800 + 4.2 = $2004.20') + '</span></div></div>', "substitute eight hundred", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">2.5 × 0.8 + 4.2 = $6.20</span></div></div>', "nought point eight", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. A printer charges sixty five dollars for one hundred flyers, and one hundred and ten dollars for two hundred and fifty flyers. Assume the cost is linear. Find the model, interpret both numbers, and predict the cost of two hundred flyers and of two thousand flyers. Which prediction is more reliable?",
    "Pause the video and have a go first.",
    "Welcome back. The gradient is one hundred and ten minus sixty five, over two hundred and fifty minus one hundred. Forty five over one hundred and fifty is nought point three.",
    "Then sixty five equals nought point three times one hundred, plus c. So c is thirty five, and C equals nought point three n, plus thirty five, where C is the cost in dollars and n is the number of flyers.",
    "In words, there's a fixed set-up fee of thirty five dollars, then thirty cents for each flyer.",
    "Two hundred flyers cost sixty plus thirty five, which is ninety five dollars. Two thousand flyers would be six hundred and thirty five dollars.",
    "Two hundred is inside the data, between one hundred and two hundred and fifty, so that prediction is more reliable. Two thousand is well outside it, so that's extrapolation. The printer might charge a different rate for a big order."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">100 flyers cost $65 and 250 flyers cost $110. Assume the cost is linear. Find and interpret the model. Predict the cost of 200 and 2000 flyers. Which is more reliable?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">m = ' + frac('110 − 65', '250 − 100') + ' = ' + frac('45', '150') + ' = 0.3</span></div>', "one hundred and ten minus", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">65 = 0.3 × 100 + c → ' + hl('C = 0.3n + 35') + '</span></div>', "Then sixty five", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">$35 set-up fee, then $0.30 per flyer</span></div>', "a fixed set-up fee", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">n = 200: ' + hl('$95') + ' · n = 2000: $635</span></div>', "Two hundred flyers cost", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">200 is more reliable (interpolation)</span></div>', "that prediction is", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "Here's linear models in one line. The intercept is the starting value, the gradient is the rate with its units, and predictions are safest inside the data.",
    "Next up is simultaneous linear equations, where you find the exact point where two lines like these meet.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('y = mx + c') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">c</span><span class="sm">starting value or fixed fee</span></div>', "The intercept is", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">m</span><span class="sm">rate of change, with units</span></div>', "the gradient is", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">predict</span><span class="sm">safest inside the data</span></div>', "predictions are safest", ""),
  (1, "stamp", '<div class="tag gap">Next up: Simultaneous linear equations →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Linear Models: What the 2 Numbers Mean (and When to Stop)",
    hook="How to use a linear model in context: what the gradient and y-intercept mean, how to build the equation from two data points, and interpolation vs extrapolation. Worked examples with C = 2.5d + 4.2 and an exam-style question.",
    chapters=["A candle with a negative height?", "The idea: what the gradient and intercept mean", "Example 1: using a taxi fare model",
              "Example 2: building a model from two data points", "Interpolation vs extrapolation", "Back to the hook: limits of the model",
              "Common mistakes that cost marks", "Exam-style question: printing flyers", "Summary"],
    covered=["Interpreting the gradient as a rate, with units",
             "Interpreting the intercept as a starting value or fixed fee",
             "Building a linear model from two data points",
             "Making predictions and solving for the input",
             "Interpolation, extrapolation and the limits of a model"],
    assumes="y = mx + c and solving linear equations",
    problems=[(0, "A 24 cm candle burns down 1.5 cm per hour. How tall is it after 20 hours?"),
              (2, "A taxi fare is C = 2.5d + 4.2. Find the cost of 12 km, and the distance for a $24.20 fare."),
              (3, "A pool is 50 cm deep after 2 hours and 95 cm deep after 5 hours. Find the linear model."),
              (7, "100 flyers cost $65 and 250 flyers cost $110. Assume the cost is linear. Find and interpret the model, then predict the cost of 200 and 2000 flyers. Which is more reliable?")],
    tags=["linear models", "linear modelling", "interpret gradient and intercept", "interpolation and extrapolation",
          "gradient in context", "fixed fee and rate", "linear equations word problems", "limits of a model", "general maths", "y = mx + c"],
    hashtags=["maths", "algebra", "linearmodels"],
)
THUMB = dict(title_a="LINEAR", title_b="MODELS", pen="H = 24 − 1.5t",
             head="<span class=\"strike\">−6 CM<b></b></span> <span class=\"hlwrap\">TALL?<b></b></span>",
             stamp_big="t ≤ 16", stamp_small="the limit")
SHORTS = [dict(title="This candle is −6 cm tall. What went wrong?", scenes=[0, 5],
               caption_hook="A candle that's −6 cm tall?!")]
