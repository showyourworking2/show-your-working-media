"""Currency exchange (FIN06)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "FIN06"
TITLE = "Currency exchange"
FOOTER = "Financial maths"

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "You change one thousand Australian dollars into US dollars for a trip. Then the trip's cancelled, so you change it all straight back.",
    "Do you get your thousand dollars back? No. You lose almost ninety dollars, without spending a cent.",
    "By the end of this video you'll know which way to multiply and divide, which rate the bank uses, and where that money went."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · there and back</div>', None, ""),
  (0, "pen", '<div class="pen huge">AUD 1000 → USD → AUD</div>', "one thousand Australian dollars", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('back to $1000') + '</div>', "thousand dollars back", ""),
  (1, "stamp", '<div class="tag">You lose almost $90.</div>', "almost ninety dollars", ""),
  (2, "up",  '<div class="big gap">' + hl('× going out, ÷ coming back') + '</div>', "multiply and divide", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "An exchange rate like A U D one equals U S D nought point six five means one Australian dollar buys sixty five US cents.",
    "To change Australian dollars into the foreign currency, multiply by the rate.",
    "To change foreign currency back into Australian dollars, divide by the rate.",
    "Then do a quick sense check. Here one Aussie dollar is worth less than one US dollar, so you should get fewer US dollars than the Aussie dollars you started with."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Reading an exchange rate</div>', None, ""),
  (0, "pen", '<div class="pen big2">AUD 1 = USD 0.65</div>', "sixty five US cents", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + hl('AUD → foreign: × rate') + '</span></div>', "multiply by the rate", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('foreign → AUD: ÷ rate') + '</span></div>', "divide by the rate", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">sense check: does the answer go the right way?</span></div>', "quick sense check", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Banks and exchange booths quote two rates, so they make money both ways.",
    "The sell rate is used when the bank sells you foreign currency. The buy rate is used when the bank buys it back from you.",
    "Here's the easy way to remember it. The bank always uses the rate that gives you less.",
    "Some also charge a fee. Either a flat fee, or a commission, which is a percentage of the amount you change."],
  label="Buy rate, sell rate and fees", layout="center", els=[
  (0, "up",  '<div class="mono">Two rates</div>', None, ""),
  (1, "up",  '<div class="sm">' + table([["", "AUD 1 ="], ["Sell rate (you get USD)", "USD 0.62"], ["Buy rate (you sell USD back)", "USD 0.68"]]) + '</div>', "The sell rate", ""),
  (2, "up",  '<div class="mid gap">' + hl('the bank uses the rate that gives you less') + '</div>', "gives you less", ""),
  (3, "pen", '<div class="pen">fee: flat $ or a % commission</div>', "a percentage of the amount", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Change one thousand five hundred Australian dollars into euros, at A U D one equals E U R nought point six one.",
    "Australian to foreign, so multiply. One thousand five hundred times nought point six one is nine hundred and fifteen euros.",
    "Sense check. One Aussie dollar buys less than one euro, so fewer euros makes sense."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · AUD to euros</div>', None, ""),
  (0, "pen", '<div class="pen huge">AUD 1500, rate 0.61</div>', "one thousand five hundred Australian dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">AUD → EUR: × 0.61</span></div>', "so multiply", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">1500 × 0.61 = ' + hl('EUR 915') + '</span></div>', "nine hundred and fifteen euros", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm">915 &lt; 1500 · makes sense</span></div>', "makes sense", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. You come home from Japan with forty five thousand yen. The rate is A U D one equals J P Y ninety seven point five. How many Australian dollars is that?",
    "Foreign to Australian, so divide. Forty five thousand divided by ninety seven point five.",
    "That's four hundred and sixty one point five three eight and so on. To the nearest cent, four hundred and sixty one dollars fifty four.",
    "Sense check. One Aussie dollar buys almost a hundred yen, so a big pile of yen is a much smaller number of dollars."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · yen back to AUD</div>', None, ""),
  (0, "pen", '<div class="pen huge">JPY 45 000, rate 97.5</div>', "forty five thousand yen", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">JPY → AUD: ÷ 97.5</span></div>', "so divide", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">45 000 ÷ 97.5 = 461.538…</span></div>', "four hundred and sixty one point five three eight", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm"><b>AUD 461.54</b> to the nearest cent</span></div>', "nearest cent", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three, with a fee. You change eight hundred Australian dollars into US dollars at A U D one equals U S D nought point six six. The booth takes a one and a half percent commission from your Aussie dollars first.",
    "The commission is one and a half percent of eight hundred, which is twelve dollars.",
    "That leaves seven hundred and eighty eight Australian dollars to change.",
    "Seven hundred and eighty eight times nought point six six is five hundred and twenty dollars and eight cents, in US dollars."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · with commission</div>', None, ""),
  (0, "pen", '<div class="pen big2">AUD 800, rate 0.66, 1.5% fee</div>', "eight hundred Australian dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">fee = 0.015 × 800 = $12</span></div>', "twelve dollars", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">800 − 12 = AUD 788</span></div>', "seven hundred and eighty eight Australian dollars", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">788 × 0.66 = ' + hl('USD 520.08') + '</span></div>', "five hundred and twenty dollars and eight cents", ""),]))

SCENES.append(dict(padtop=110, padtop_v=0, beats=[
    "Now back to the opening question. One thousand Australian dollars to US dollars and straight back, using the two rates from before.",
    "Going out, the bank sells you US dollars at nought point six two. One thousand times nought point six two is six hundred and twenty US dollars.",
    "Coming back, the bank buys them at nought point six eight. Six hundred and twenty divided by nought point six eight is nine hundred and eleven dollars seventy six.",
    "You've lost eighty eight dollars and twenty four cents. That's the gap between the two rates, and it's how the bank makes its money."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">AUD 1000 → USD → AUD</div>', "One thousand Australian dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">1000 × 0.62 = USD 620</span></div>', "six hundred and twenty US dollars", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">620 ÷ 0.68 = AUD 911.76</span></div>', "nine hundred and eleven dollars seventy six", ""),
  (3, "up",  '<div class="res">' + CROSS + '<span class="sm mr"><b>lost $88.24</b></span></div>', "eighty eight dollars and twenty four cents", ""),
  (3, "stamp", '<div class="tag">The gap between the rates.</div>', "gap between the two rates", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Multiplying when you're converting back. Two hundred and forty euros times nought point six one gives one hundred and forty six dollars forty.",
    "But a euro is worth more than an Aussie dollar here, so you should get more dollars, not fewer. Divide. Two hundred and forty over nought point six one is three hundred and ninety three dollars forty four.",
    "Mistake two. Using the rate that suits you. Changing five hundred Aussie dollars at the buy rate of nought point six eight gives three hundred and forty US dollars.",
    "The bank sells you US dollars at the sell rate, nought point six two. You get three hundred and ten US dollars."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · multiplying on the way back</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('EUR 240 × 0.61 = AUD 146.40') + '</span></div></div>', "one hundred and forty six dollars forty", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">240 ÷ 0.61 = AUD 393.44</span></div></div>', "three hundred and ninety three dollars forty four", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the wrong rate</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('500 × 0.68 = USD 340') + '</span></div></div>', "three hundred and forty US dollars", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">500 × 0.62 = USD 310</span></div></div>', "three hundred and ten US dollars", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Priya changes two thousand four hundred Australian dollars into New Zealand dollars at a sell rate of A U D one equals N Z D one point nought eight, and pays a two percent commission on the Aussie dollars. After the trip she changes three hundred and fifty New Zealand dollars back at a buy rate of one point one four, with no fee. How many New Zealand dollars does she get, and how many Aussie dollars does she get back?",
    "Pause the video and have a go first.",
    "Welcome back. The commission is two percent of two thousand four hundred, which is forty eight dollars. That leaves two thousand three hundred and fifty two Aussie dollars.",
    "Australian to foreign, so multiply. Two thousand three hundred and fifty two times one point nought eight is two thousand five hundred and forty New Zealand dollars and sixteen cents.",
    "Coming back, foreign to Australian, so divide. Three hundred and fifty over one point one four is three hundred and seven point nought one seven and so on.",
    "So she gets back three hundred and seven dollars and two cents, in Aussie dollars."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">AUD 2400 → NZD, sell rate 1.08, 2% commission. Later NZD 350 → AUD, buy rate 1.14. Find both amounts.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">fee = 0.02 × 2400 = $48</span></div>', "forty eight dollars", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">2400 − 48 = AUD 2352</span></div>', "two thousand three hundred and fifty two Aussie dollars", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">2352 × 1.08 = ' + hl('NZD 2540.16') + '</span></div>', "sixteen cents", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">350 ÷ 1.14 = 307.017…</span></div>', "three hundred and seven point nought one seven", ""),
  (5, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('AUD 307.02') + '</span></div>', "three hundred and seven dollars and two cents", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, currency exchange. Australian dollars to foreign, multiply by the rate. Foreign back to Australian, divide.",
    "The bank uses the rate that gives you less. And take any commission off the amount it's charged on.",
    "And always sense check which way the answer should go.",
    "Next in the playlist is shares, dividends and the P E ratio.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('× out, ÷ back') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">AUD → foreign</span><span class="sm">× rate</span></div>', "multiply by the rate", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">foreign → AUD</span><span class="sm">÷ rate</span></div>', "divide", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">rates</span><span class="sm">the one that gives you less</span></div>', "gives you less", ""),
  (3, "stamp", '<div class="tag gap">Next up: Shares, dividends and P/E →</div>', None, ""),]))

YT = dict(
    title="Currency Exchange: Multiply or Divide? 3 Rules",
    hook="How to convert currency using exchange rates: when to multiply and when to divide, converting AUD to foreign currency and back, buy and sell rates, and commission fees. Worked examples and an exam-style question, plus why changing money there and back loses you money.",
    chapters=["The there-and-back trap", "Reading an exchange rate: multiply or divide", "Buy rate, sell rate and fees",
              "Example 1: AUD to euros", "Example 2: yen back to AUD", "Example 3: commission fees",
              "Back to the hook: where the money went", "Common mistakes that cost marks", "Exam-style question: NZ trip", "Summary"],
    covered=["Reading an exchange rate such as AUD 1 = USD 0.65",
             "Converting AUD to a foreign currency (multiply) and back (divide)",
             "Buy and sell rates",
             "Flat fees and percentage commission",
             "Sense-checking the direction of a conversion"],
    assumes="decimals and percentages",
    problems=[(0, "Change AUD 1000 to USD at 0.62 and back at 0.68. How much do you get back?"),
              (3, "Change AUD 1500 to euros at AUD 1 = EUR 0.61."),
              (4, "Change JPY 45 000 to AUD at AUD 1 = JPY 97.5."),
              (5, "Change AUD 800 to USD at 0.66 after a 1.5% commission."),
              (8, "AUD 2400 to NZD at 1.08 with 2% commission; later NZD 350 back at 1.14. Find both amounts.")],
    tags=["currency exchange", "exchange rates", "how to convert currency", "currency conversion maths", "buy and sell rates",
          "commission exchange rate", "consumer arithmetic", "financial maths", "general maths"],
    hashtags=["maths", "financialmaths", "currency"],
)
THUMB = dict(title_a="CURRENCY", title_b="EXCHANGE", pen="AUD 1000 → USD → AUD",
             head="<span class=\"hlwrap\">−$88<b></b></span> FOR NOTHING?",
             stamp_big="× ÷", stamp_small="which one")
SHORTS = [dict(title="Change money there and back and you lose $88", scenes=[0, 6],
               caption_hook="Change $1000 to US dollars and straight back. You lose $88.")]
