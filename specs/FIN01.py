"""Wages, salaries, overtime, commission and piecework (FIN01)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num, table

ID = "FIN01"
TITLE = "Wages, salaries, overtime, commission and piecework"
FOOTER = "Financial maths"

SCENES = []
SCENES.append(dict(padtop=120, beats=["Mia earns twenty four dollars eighty an hour. Last week she worked thirty eight normal hours, four hours on Saturday at time and a half, and three hours on Sunday at double time.", "A lot of students add up the hours, get forty five, and multiply. That's a hundred and twenty four dollars short.", "By the end of this video you'll work out pay from any wage, salary, overtime, commission or piecework question, and get every cent."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · gross pay (before tax)</div>', None, ""),
  (0, "pen", '<div class="pen huge">$24.80 an hour</div>', "twenty four dollars eighty", ""),
  (0, "up",  '<div class="sm">38 h normal · 4 h at time-and-a-half · 3 h at double time</div>', "thirty eight normal hours", ""),
  (1, "up",  '<div class="mid gap">' + strike('45 × $24.80') + '</div>', "get forty five", ""),
  (1, "stamp", '<div class="tag">$124 short.</div>', "a hundred and twenty four dollars short", ""),
  (2, "up",  '<div class="mono gap">Wages · salaries · overtime · commission · piecework</div>', "every cent", ""),]))
SCENES.append(dict(padtop=90, beats=["Start with the two main ways people get paid. A wage is paid by the hour. A salary is a fixed amount for the whole year.", "To turn a yearly salary into a pay packet, divide by how many pay periods are in a year.", "There are fifty two weeks in a year, twenty six fortnights, and twelve months.", "So a salary of seventy eight thousand dollars is one thousand five hundred dollars a week, three thousand dollars a fortnight, or six thousand five hundred dollars a month.", "Notice the monthly pay is not four times the weekly pay. A month is a bit more than four weeks."],
  label="Wages and salaries", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">Wage</span><span class="sm">paid per hour</span></div>', "A wage", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Salary</span><span class="sm">fixed amount per year</span></div>', "A salary is", ""),
  (1, "pen", '<div class="pen mid gap">pay per period = ' + frac('yearly salary', 'periods in a year') + '</div>', "divide by", ""),
  (2, "up",  '<div class="mono">52 weeks · 26 fortnights · 12 months</div>', "fifty two weeks", ""),
  (3, "pen", '<div class="pen">$78&nbsp;000 ÷ 52 = $1500 a week</div>', "one thousand five hundred dollars a week", ""),
  (3, "pen", '<div class="pen">$78&nbsp;000 ÷ 26 = $3000 a fortnight</div>', "three thousand dollars a fortnight", ""),
  (3, "pen", '<div class="pen">$78&nbsp;000 ÷ 12 = ' + hl('$6500 a month') + '</div>', "six thousand five hundred dollars a month", ""),
  (4, "up",  '<div class="sm mr gap">Monthly ≠ 4 × weekly</div>', "not four times", ""),]))
SCENES.append(dict(padtop=110, beats=["On top of a normal wage, there are three common extras.", "Overtime. Hours outside normal hours are paid at a higher rate. Time and a half means one and a half times the normal rate. Double time means two times.", "Commission. Salespeople often get a percentage of what they sell, sometimes on top of a fixed weekly amount called a retainer.", "And piecework. You're paid for each item you make or pick, not for the hours."],
  label="Overtime, commission, piecework", layout="cards", els=[
  (0, "up",  '<div class="mid">Three ways to earn more</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">Overtime</div><div class="pen sm2">time-and-a-half = 1.5 × rate</div><div class="pen sm2">double time = 2 × rate</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">Commission</div><div class="pen sm2">a % of sales</div><div class="sm">often + a retainer</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">Piecework</div><div class="pen sm2">a rate per item</div><div class="sm">not per hour</div></div>', None, ""),]))
SCENES.append(dict(padtop=130, beats=["Example one. Which job pays more over a year: two thousand eight hundred and eighty dollars a fortnight, or six thousand two hundred dollars a month?", "Turn both into yearly amounts. There are twenty six fortnights in a year, so two thousand eight hundred and eighty times twenty six is seventy four thousand eight hundred and eighty dollars.", "There are twelve months, so six thousand two hundred times twelve is seventy four thousand four hundred dollars.", "So the fortnightly job pays more, by four hundred and eighty dollars a year. Six thousand two hundred a month looks bigger, but a month isn't two fortnights."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · which pays more?</div>', None, ""),
  (0, "pen", '<div class="pen">A: $2880 a fortnight</div>', "two thousand eight hundred and eighty dollars a fortnight", ""),
  (0, "pen", '<div class="pen">B: $6200 a month</div>', "six thousand two hundred dollars a month", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">A: $2880 × 26 = $74&nbsp;880 a year</span></div>', "twenty six fortnights", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">B: $6200 × 12 = $74&nbsp;400 a year</span></div>', "twelve months", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>Fortnightly pays more</b>, by $480 a year</span></div>', "fortnightly job pays more", ""),]))
SCENES.append(dict(padtop=130, beats=["Example two. Ava sews cushion covers and is paid three dollars forty for each one. Monday to Friday she makes forty two, thirty eight, forty five, forty and thirty five covers. How much does she earn?", "Add up the covers first. That's two hundred covers.", "Two hundred times three dollars forty is six hundred and eighty dollars.", "She worked forty hours that week. What's that per hour? Six hundred and eighty divided by forty is seventeen dollars an hour."],
  label="Example 2: piecework", els=[
  (0, "up",  '<div class="mono">Example 2 · piecework</div>', None, ""),
  (0, "pen", '<div class="pen big">$3.40 per cover</div>', "three dollars forty", ""),
  (0, "up",  table([["Mon", "Tue", "Wed", "Thu", "Fri"], ["42", "38", "45", "40", "35"]]), "Monday to Friday", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">42 + 38 + 45 + 40 + 35 = 200 covers</span></div>', "two hundred covers", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">200 × $3.40 = ' + hl('$680') + '</span></div>', "six hundred and eighty dollars", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">$680 ÷ 40 h = $17 an hour</span></div>', "seventeen dollars an hour", ""),]))
SCENES.append(dict(padtop=110, beats=["Example three. Leo sells phones. He's paid a retainer of four hundred and fifty dollars a week, plus four percent commission on sales over five thousand dollars. This week he sold eighteen thousand five hundred dollars of phones. Find his pay.", "Read it carefully. The commission is only on sales over five thousand. So the commission part is eighteen thousand five hundred minus five thousand, which is thirteen thousand five hundred dollars.", "Four percent is zero point zero four. Zero point zero four times thirteen thousand five hundred is five hundred and forty dollars.", "Add the retainer. Four hundred and fifty plus five hundred and forty is nine hundred and ninety dollars."],
  label="Example 3: commission", els=[
  (0, "up",  '<div class="mono">Example 3 · retainer + commission</div>', None, ""),
  (0, "up",  '<div class="pen">$450 a week + 4% on sales over $5000</div>', "retainer of four hundred and fifty dollars", ""),
  (0, "up",  '<div class="sm">This week: sold $18&nbsp;500</div>', "eighteen thousand five hundred dollars of phones", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">$18&nbsp;500 − $5000 = $13&nbsp;500</span></div>', "So the commission part", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">0.04 × $13&nbsp;500 = $540</span></div>', "Four percent is", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">$450 + $540 = ' + hl('$990') + '</span></div>', "Add the retainer", ""),]))
SCENES.append(dict(padtop=60, beats=["Now back to Mia. Twenty four dollars eighty an hour, thirty eight normal hours, four hours at time and a half, three hours at double time.", "Work out each part separately. Normal pay: thirty eight times twenty four dollars eighty is nine hundred and forty two dollars forty.", "Time and a half: four hours, times one point five, times twenty four dollars eighty, is one hundred and forty eight dollars eighty.", "Double time: three hours, times two, times twenty four dollars eighty, is also one hundred and forty eight dollars eighty.", "Add them up. Mia's gross pay, her pay before tax, is one thousand two hundred and forty dollars.", "The shortcut answer, forty five times twenty four eighty, gives one thousand one hundred and sixteen dollars. That's the hundred and twenty four dollars short."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to Mia · $24.80 an hour</div>', None, ""),
  (0, "up",  '<div class="sm">38 h normal · 4 h at time-and-a-half · 3 h at double time</div>', "thirty eight normal hours", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">38 × $24.80 = $942.40</span></div>', "Normal pay", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">4 × 1.5 × $24.80 = $148.80</span></div>', "Time and a half:", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">3 × 2 × $24.80 = $148.80</span></div>', "Double time:", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">$942.40 + $148.80 + $148.80 = ' + hl('$1240') + '</span></div>', "gross pay", ""),
  (5, "up",  '<div class="res">' + CROSS + '<span class="sm mr">' + strike('45 × $24.80 = $1116') + ' · $124 short</span></div>', "The shortcut answer", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Turning weekly pay into monthly pay by multiplying by four.", "A year has fifty two weeks but only twelve months. Multiply by fifty two to get the year, then divide by twelve. Fifteen hundred a week is six thousand five hundred a month, not six thousand.", "Mistake two. Writing four percent as zero point four.", "Zero point four is forty percent. Four percent is zero point zero four. On thirteen thousand five hundred dollars, that's the difference between five hundred and forty dollars and five thousand four hundred."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · weekly to monthly</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('$1500 × 4 = $6000 a month') + '</span></div></div>', "multiplying by four", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">$1500 × 52 ÷ 12 = $6500 a month</span></div></div>', "Multiply by fifty two", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · percentages</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('4% = 0.4 → $5400') + '</span></div></div>', "zero point four", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">4% = 0.04 → 0.04 × $13&nbsp;500 = $540</span></div></div>', "Four percent is zero point zero four", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Sam earns a salary of sixty seven thousand six hundred dollars a year. He takes four weeks of annual leave, and gets a leave loading of seventeen and a half percent on four weeks of normal pay. Find his total pay for the four weeks of leave.", "Pause the video and have a go first.", "Welcome back. Leave loading is an extra amount paid on top of your normal pay while you're on annual leave. Here it's seventeen and a half percent of four weeks' pay.", "First, the weekly pay. Sixty seven thousand six hundred divided by fifty two is one thousand three hundred dollars a week.", "Four weeks of normal pay is four times one thousand three hundred, which is five thousand two hundred dollars.", "Leave loading. Seventeen and a half percent is zero point one seven five. Zero point one seven five times five thousand two hundred is nine hundred and ten dollars.", "Total pay for the leave is five thousand two hundred plus nine hundred and ten, which is six thousand one hundred and ten dollars."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Sam earns $67&nbsp;600 a year. He takes 4 weeks of annual leave with 17.5% leave loading on 4 weeks\' normal pay. Find his total pay for the 4 weeks.</span></div>', None, ""),
  (2, "up",  '<div class="wl s"><span class="num ghost"></span><span class="mono">leave loading = extra % on top of normal pay during leave</span></div>', "Leave loading is", ""),
  (3, "pen", '<div class="wl s">' + num(1) + '<span class="pen">$67&nbsp;600 ÷ 52 = $1300 a week</span></div>', "First, the weekly pay", ""),
  (4, "pen", '<div class="wl s">' + num(2) + '<span class="pen">4 × $1300 = $5200</span></div>', "Four weeks of normal pay", ""),
  (5, "pen", '<div class="wl s">' + num(3) + '<span class="pen">0.175 × $5200 = $910</span></div>', "Leave loading. Seventeen", ""),
  (6, "pen", '<div class="wl s">' + num(4) + '<span class="pen">$5200 + $910 =</span><span class="pen ans">' + hl('$6110') + '</span></div>', "Total pay", ""),]))
SCENES.append(dict(padtop=150, beats=["So, pay in one line each. Salary: divide by fifty two, twenty six or twelve. Overtime: times one and a half or two. Commission: a percentage of sales. Piecework: a rate per item. And leave loading: seventeen and a half percent extra on leave pay.", "Next up is income tax, where you'll see how much of this pay actually ends up in your bank account.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq" style="width:420px;white-space:nowrap">Salary</span><span class="sm">÷ 52, 26 or 12</span></div>', "Salary:", ""),
  (0, "up",  '<div class="srow"><span class="eq pn" style="width:420px;white-space:nowrap">Overtime</span><span class="sm">× 1.5 or × 2</span></div>', "Overtime:", ""),
  (0, "up",  '<div class="srow"><span class="eq" style="width:420px;white-space:nowrap">Commission</span><span class="sm">% of sales</span></div>', "Commission:", ""),
  (0, "up",  '<div class="srow"><span class="eq mr" style="width:420px;white-space:nowrap">Piecework</span><span class="sm">rate per item</span></div>', "Piecework:", ""),
  (0, "up",  '<div class="srow"><span class="eq pn" style="width:420px;white-space:nowrap">Leave loading</span><span class="sm">17.5% extra on leave</span></div>', "leave loading:", ""),
  (1, "stamp", '<div class="tag gap">Next up: Income tax, PAYG and the Medicare levy →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Wages & Overtime: Don't Lose $124 Adding the Hours",
    hook="How to calculate wages and salaries: weekly, fortnightly and monthly pay from a salary, overtime at time-and-a-half and double time, commission, piecework and leave loading. Worked examples and the two mistakes that cost marks.",
    chapters=["The overtime question", "Wages and salaries: weekly, fortnightly, monthly", "Overtime, commission and piecework",
              "Example 1: fortnightly vs monthly salary", "Example 2: piecework", "Example 3: retainer plus commission",
              "Back to the question: overtime pay", "Common mistakes that cost marks", "Exam-style question: leave loading", "Summary"],
    covered=["Converting a yearly salary to weekly (÷ 52), fortnightly (÷ 26) and monthly (÷ 12) pay",
             "Overtime: time-and-a-half (1.5 × rate) and double time (2 × rate)",
             "Commission on sales, with a retainer and a sales threshold",
             "Piecework pay and the equivalent hourly rate",
             "Annual leave loading of 17.5%"],
    assumes="percentages and decimals",
    problems=[(3, "Which pays more over a year: $2880 a fortnight or $6200 a month?"),
              (4, "Ava is paid $3.40 per cover and makes 42, 38, 45, 40 and 35 covers in a week. Find her pay. She worked 40 hours: what is that per hour?"),
              (5, "Leo earns $450 a week plus 4% commission on sales over $5000. He sells $18 500. Find his pay."),
              (6, "Mia earns $24.80 an hour: 38 normal hours, 4 hours at time-and-a-half and 3 hours at double time. Find her gross pay."),
              (8, "Sam earns $67 600 a year and gets 17.5% leave loading on 4 weeks' pay. Find his total pay for 4 weeks of leave.")],
    tags=["wages and salaries", "overtime pay", "time and a half", "double time", "commission maths", "piecework",
          "leave loading", "salary to weekly pay", "consumer arithmetic", "earning money maths"],
    hashtags=["maths", "financialmaths", "overtime"],
)
THUMB = dict(title_a="OVERTIME", title_b="PAY", pen="38 h + 4 h × 1.5 + 3 h × 2",
             head="NOT <span class=\"strike\">45 h<b></b></span> <span class=\"hlwrap\">× RATE<b></b></span>",
             stamp_big="×1.5", stamp_small="time + ½")
SHORTS = [dict(title="Don't add the overtime hours", scenes=[0, 6], caption_hook="Adding up overtime hours? You just lost $124.")]
