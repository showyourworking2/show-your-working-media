"""Shares: dividends, dividend yield and P/E ratio (FIN07)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "FIN07"
TITLE = "Shares: dividends, dividend yield and P/E ratio"
FOOTER = "Financial maths"

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "Two shares. Share A pays a two dollar dividend. Share B pays only ninety cents. Which one pays you more for your money?",
    "It's tempting to pick A, because two dollars is bigger. But A costs fifty dollars a share, and B costs fifteen. Per dollar you invest, B pays more.",
    "The number that settles it is the dividend yield. Let's build it, then do the P E ratio and brokerage too."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · comparing shares</div>', None, ""),
  (0, "pen", '<div class="pen huge">A pays $2.00 · B pays $0.90</div>', "two dollar dividend", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('A, because $2 is bigger') + '</div>', "two dollars is bigger", ""),
  (1, "stamp", '<div class="tag">B pays more per dollar.</div>', "B pays more", ""),
  (2, "up",  '<div class="big gap">' + hl('dividend yield') + '</div>', "dividend yield", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "A share is a small piece of a company. If you own shares, the company may pay you part of its profit. That payment is a dividend.",
    "Dividends are quoted per share, usually in cents. Your total dividend is the number of shares times the dividend per share.",
    "The dividend yield is the yearly dividend per share, divided by the share price, times one hundred. It tells you the percentage return from dividends.",
    "The price to earnings ratio, or P E ratio, is the share price divided by the earnings per share. Earnings per share is the company's profit divided by the number of shares."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Shares and dividends</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">total dividend = shares × dividend per share</span></div>', "number of shares times", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('yield = dividend per share ÷ price × 100%') + '</span></div>', "divided by the share price", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('P/E = price ÷ earnings per share') + '</span></div>', "price to earnings ratio", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">EPS = profit ÷ number of shares</span></div>', "Earnings per share is", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. You own one thousand two hundred shares in a company that pays a dividend of thirty four cents per share. The share price is eight dollars fifty. Find your total dividend and the dividend yield.",
    "Total dividend is one thousand two hundred times thirty four cents. Write the cents as dollars first. One thousand two hundred times nought point three four is four hundred and eight dollars.",
    "Dividend yield is nought point three four divided by eight point five, times one hundred.",
    "That's four percent. Every dollar you've got in this share earns you four cents a year in dividends."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · dividends and yield</div>', None, ""),
  (0, "pen", '<div class="pen big2">1200 shares, 34c dividend, $8.50</div>', "thirty four cents per share", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">1200 × $0.34 = $408</span></div>', "four hundred and eight dollars", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">0.34 ÷ 8.50 = 0.04 → × 100</span></div>', "divided by eight point five", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>dividend yield = 4%</b></span></div>', "That's four percent", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. A company makes a profit of forty two million dollars, and has fifty million shares. Its share price is twelve dollars sixty. Find the P E ratio.",
    "First the earnings per share. Forty two million divided by fifty million is eighty four cents per share.",
    "Now the P E ratio. Twelve dollars sixty divided by nought point eight four is fifteen.",
    "A P E of fifteen means buyers are paying fifteen dollars for every one dollar the company earns per share. A lower P E means you pay less for each dollar of earnings."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · the P/E ratio</div>', None, ""),
  (0, "pen", '<div class="pen big2">profit $42 m, 50 m shares, $12.60</div>', "forty two million dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">EPS = 42 m ÷ 50 m = $0.84</span></div>', "eighty four cents per share", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">P/E = 12.60 ÷ 0.84 = ' + hl('15') + '</span></div>', "is fifteen", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">$15 paid per $1 of earnings</span></div>', "fifteen dollars for every one dollar", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three, with brokerage. Brokerage is the fee you pay a broker to buy or sell shares, and you pay it both times.",
    "You buy five hundred shares at six dollars forty, with one percent brokerage. Five hundred times six forty is three thousand two hundred dollars, and one percent of that is thirty two dollars brokerage. Total, three thousand two hundred and thirty two dollars.",
    "Later you sell them at seven dollars ten. Five hundred times seven ten is three thousand five hundred and fifty dollars. One percent brokerage is thirty five fifty, so take that off. You receive three thousand five hundred and fourteen dollars fifty.",
    "Profit is three thousand five hundred and fourteen fifty, minus three thousand two hundred and thirty two. That's two hundred and eighty two dollars fifty."],
  label="Example 3: brokerage", els=[
  (0, "up",  '<div class="mono">Example 3 · brokerage both ways</div>', None, ""),
  (1, "pen", '<div class="pen big2">500 shares: buy $6.40, sell $7.10, 1%</div>', "five hundred shares", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">buy: 500 × 6.40 = 3200, + 1% = 3200 + 32 = $3232</span></div>', "three thousand two hundred and thirty two dollars", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">sell: 500 × 7.10 = 3550, − 1% = 3550 − 35.50 = $3514.50</span></div>', "three thousand five hundred and fourteen dollars fifty", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">3514.50 − 3232 = ' + hl('$282.50') + '</span></div>', "two hundred and eighty two dollars fifty", ""),]))

SCENES.append(dict(padtop=110, padtop_v=0, beats=[
    "Now back to the opening question. Share A pays two dollars and costs fifty dollars. Share B pays ninety cents and costs fifteen dollars.",
    "Share A's yield is two divided by fifty, times one hundred. That's four percent.",
    "Share B's yield is nought point nine divided by fifteen, times one hundred. That's six percent.",
    "So B pays more for your money. Six cents a year for every dollar, against four. The bigger dividend isn't the better deal."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">A: $2.00 on $50 · B: $0.90 on $15</div>', "Share A pays", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">A: 2 ÷ 50 × 100 = 4%</span></div>', "That's four percent", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">B: 0.90 ÷ 15 × 100 = ' + hl('6%') + '</span></div>', "That's six percent", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>B pays more per dollar invested</b></span></div>', "So B pays more", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Mixing cents and dollars. Thirty four divided by eight fifty gives four hundred percent. No share pays that.",
    "Put both in dollars. Nought point three four divided by eight point five is four percent.",
    "Mistake two. Forgetting brokerage. Seven ten minus six forty is seventy cents a share, and seventy cents on five hundred shares is three hundred and fifty dollars. But that ignores the fees.",
    "Take brokerage off on the way in and on the way out. The real profit is two hundred and eighty two dollars fifty."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · cents and dollars</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('34 ÷ 8.50 × 100 = 400%') + '</span></div></div>', "four hundred percent", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">0.34 ÷ 8.50 × 100 = 4%</span></div></div>', "Put both in dollars", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · brokerage</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('(7.10 − 6.40) × 500 = $350') + '</span></div></div>', "three hundred and fifty dollars", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">3514.50 − 3232 = $282.50</span></div></div>', "real profit", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. A company earns a profit of eighteen million dollars and has twenty four million shares. Its shares trade at nine dollars, and it pays a dividend of forty five cents per share. Jo owns two thousand shares. Find the earnings per share, the P E ratio, Jo's total dividend, and the dividend yield.",
    "Pause the video and have a go first.",
    "Welcome back. Earnings per share is eighteen million divided by twenty four million, which is seventy five cents.",
    "The P E ratio is nine divided by nought point seven five, which is twelve.",
    "Jo's total dividend is two thousand times nought point four five, which is nine hundred dollars.",
    "And the dividend yield is nought point four five divided by nine, times one hundred, which is five percent."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Profit $18 m, 24 m shares, price $9, dividend 45c. Jo has 2000 shares. Find EPS, P/E, total dividend, yield.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">EPS = 18 m ÷ 24 m = $0.75</span></div>', "seventy five cents", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">P/E = 9 ÷ 0.75 = 12</span></div>', "which is twelve", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">2000 × 0.45 = $900</span></div>', "nine hundred dollars", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">0.45 ÷ 9 × 100 = 5%</span></div>', "five percent", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm ans">' + hl('EPS $0.75 · P/E 12 · $900 · 5%') + '</span></div>', "dividend yield is", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, shares. Total dividend is shares times dividend per share.",
    "Dividend yield is dividend over price, times one hundred. It's how you compare shares fairly.",
    "The P E ratio is price over earnings per share. And brokerage is paid when you buy and again when you sell.",
    "Next in the playlist is simple interest and straight line depreciation.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (1, "up",  '<div class="big">' + hl('yield = dividend ÷ price × 100%') + '</div>', "Dividend yield is", ""),
  (0, "up",  '<div class="srow"><span class="eq">dividend</span><span class="sm">shares × per-share amount</span></div>', "Total dividend", ""),
  (2, "up",  '<div class="srow"><span class="eq pn">P/E</span><span class="sm">price ÷ earnings per share</span></div>', "price over earnings", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">brokerage</span><span class="sm">buying and selling</span></div>', "brokerage is paid", ""),
  (3, "stamp", '<div class="tag gap">Next up: Simple interest and depreciation →</div>', None, ""),]))

YT = dict(
    title="Dividend Yield and P/E Ratio: Why 90c Beats $2",
    hook="How to calculate dividends, dividend yield and the P/E (price to earnings) ratio for shares, including earnings per share and brokerage when you buy and sell. Worked examples and an exam-style question, plus why the bigger dividend isn't always the better share.",
    chapters=["Which share pays more?", "Dividends, yield, EPS and the P/E ratio", "Example 1: dividends and yield",
              "Example 2: the P/E ratio", "Example 3: brokerage and profit", "Back to the hook: comparing yields",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Dividends on a share portfolio",
             "Dividend yield as a percentage of the share price",
             "Earnings per share and the price to earnings (P/E) ratio",
             "Comparing shares using dividend yield",
             "Brokerage on buying and selling, and the profit on a trade"],
    assumes="percentages and decimals",
    problems=[(0, "Share A pays $2.00 and costs $50. Share B pays $0.90 and costs $15. Which pays more for your money?"),
              (2, "1200 shares pay a 34c dividend; the price is $8.50. Find the total dividend and the yield."),
              (3, "Profit $42 million, 50 million shares, price $12.60. Find the P/E ratio."),
              (4, "Buy 500 shares at $6.40 and sell at $7.10 with 1% brokerage each way. Find the profit."),
              (7, "Profit $18 m, 24 m shares, price $9, dividend 45c, 2000 shares. Find EPS, P/E, total dividend and yield.")],
    tags=["dividend yield", "P/E ratio", "price to earnings ratio", "shares maths", "dividends", "earnings per share",
          "brokerage", "consumer arithmetic", "financial maths", "general maths"],
    hashtags=["maths", "financialmaths", "shares"],
)
THUMB = dict(title_a="DIVIDEND", title_b="YIELD", pen="$2.00 vs $0.90",
             head="BIGGER <span class=\"hlwrap\">ISN'T<b></b></span> BETTER",
             stamp_big="6%", stamp_small="beats 4%")
SHORTS = [dict(title="The bigger dividend isn't the better share", scenes=[0, 5],
               caption_hook="$2 dividend or 90 cents? The 90 cents pays more.")]
