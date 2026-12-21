"""Time zones, UTC and daylight saving (EAR02)."""
from lib import table, TICK, CROSS, hl, strike, frac, num

ID = "EAR02"
TITLE = "Time zones, UTC and daylight saving"
FOOTER = "Measurement & geometry"

GHOST = '<span class="num ghost"></span>'

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "Your plane leaves Sydney at ten a.m. on a Tuesday in December. You fly for fourteen hours. And you land in Los Angeles at five a.m. on the same Tuesday.",
    "You land five hours before you took off! That's not a typo, and it's not time travel.",
    "It's time zones. One simple method explains it, and it works for every flight question."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Sydney to Los Angeles · 14 hours</div>', None, ""),
  (0, "pen", '<div class="pen huge">leave 10 am Tue</div>', "ten a.m.", ""),
  (0, "pen", '<div class="pen huge mr">land 5 am Tue</div>', "five a.m.", ""),
  (1, "stamp", '<div class="tag">5 hours before take-off?!</div>', "five hours before", ""),
  (2, "up",  '<div class="big gap">' + hl('one method, every flight') + '</div>', "One simple method", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Start with the Earth spinning. It turns three hundred and sixty degrees in twenty four hours.",
    "Three hundred and sixty divided by twenty four is fifteen. So fifteen degrees of longitude is one hour of time.",
    "One hour is sixty minutes, so one degree is sixty divided by fifteen. Four minutes.",
    "The sun comes up in the east first. So places further east are ahead. Their clocks show a later time."],
  label="The idea: 15° is one hour", els=[
  (0, "up",  '<div class="mono">The Earth turns 360° in 24 hours</div>', None, ""),
  (1, "pen", '<div class="pen huge">360° ÷ 24 = ' + hl('15° per hour') + '</div>', "Three hundred and sixty divided", ""),
  (2, "pen", '<div class="wl"><span class="pen">1° = 60 ÷ 15 = 4 minutes</span></div>', "sixty divided by fifteen", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">further <b>east</b> = <b>ahead</b> (later time)</span></div>', "places further east", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Let's try one. Town A is at one hundred and thirty five degrees east. Town B is at sixty degrees west. It's eight a.m. on Wednesday at A. Using longitude, what time is it at B?",
    "One is east and one is west, so add. If they were both east or both west, you'd subtract. One hundred and ninety five degrees.",
    "Divide by fifteen. That's thirteen hours.",
    "B is further west, so it's behind. Go back thirteen hours from eight a.m. Eight hours back is midnight. Five more is seven p.m. on Tuesday.",
    "One warning. The angle is over one hundred and eighty, but for time, don't take it from three hundred and sixty. That's for the shortest distance. For time, you keep the full angle."],
  label="Example 1: time from longitude", els=[
  (0, "up",  '<div class="mono">Example 1 · A: 135° E · B: 60° W</div>', None, ""),
  (0, "up",  '<div class="sm">8 am Wednesday at A. What time is it at B?</div>', "eight a.m. on Wednesday", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">E and W: 135° + 60° = 195°</span></div>', "so add", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">195 ÷ 15 = ' + hl('13 hours') + '</span></div>', "Divide by fifteen", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">B is west: go back 13 hours</span></div>', "B is further west", ""),
  (3, "stamp", '<div class="answer">' + hl('7 pm Tuesday') + '</div>', "seven p.m. on Tuesday", ""),
  (4, "up",  '<div class="sm mr">For time, keep the full 195°.</div>', "keep the full angle", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Real clocks don't follow longitude exactly. Countries use time zones, and every zone is measured from U T C. That's Coordinated Universal Time, the world's reference clock.",
    "Plus means ahead of U T C. Minus means behind. Perth is U T C plus eight.",
    "Darwin and Adelaide are plus nine and a half. Brisbane, Sydney, Melbourne, Canberra and Hobart are plus ten.",
    "Then comes daylight saving. South Australia, New South Wales, the A C T, Victoria and Tasmania move their clocks one hour forward. That runs from the first Sunday in October to the first Sunday in April.",
    "So in summer, Adelaide is plus ten and a half, and Sydney is plus eleven. Queensland, the Northern Territory and Western Australia don't change."],
  label="UTC and Australian time zones", els=[
  (0, "up",  '<div class="mono">UTC = the world\'s reference clock</div>', "measured from", ""),
  (1, "up",  table([["city", "standard time"], ["Perth", "UTC+8"], ["Darwin, Adelaide", "UTC+9:30"], ["Brisbane, Sydney, Melbourne, Canberra, Hobart", "UTC+10"]]), "Perth is", ""),
  (3, "up",  '<div class="sm">first Sunday in October → first Sunday in April</div>', "first Sunday in October", ""),
  (4, "up",  table([["summer", "daylight saving"], ["Adelaide", hl("UTC+10:30")], ["Sydney, Melbourne, Canberra, Hobart", hl("UTC+11")], ["Qld, NT, WA", "no change"]]), "in summer", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Try this. It's January. You're in Perth, and you call your family at five thirty p.m. on Friday. What time is it in Brisbane, Adelaide and Sydney?",
    "Go through U T C. Perth is plus eight, so take off eight hours. Five thirty p.m. becomes nine thirty a.m. U T C.",
    "Now add each city's number. Brisbane is plus ten. Seven thirty p.m.",
    "Adelaide is on daylight saving, so it's plus ten and a half. Eight p.m.",
    "Sydney is on daylight saving too, so it's plus eleven. Eight thirty p.m.",
    "So in January, Sydney is an hour ahead of Brisbane, even though they're almost due north and south of each other."],
  label="Example 2: a summer phone call", els=[
  (0, "up",  '<div class="mono">Example 2 · Perth, 5:30 pm Friday, January</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">UTC: 5:30 pm − 8 h = ' + hl('9:30 am') + '</span></div>', "take off eight hours", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Brisbane (+10): 7:30 pm</span></div>', "Brisbane is plus ten", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Adelaide (+10:30): 8:00 pm</span></div>', "plus ten and a half", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">Sydney (+11): 8:30 pm</span></div>', "plus eleven", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">all on Friday: check each place for daylight saving</span></div>', "an hour ahead of Brisbane", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Back to that flight. Three steps, every time. Change to U T C. Add the flying time. Change to the local time where you land.",
    "Step one. Sydney in December is plus eleven. Take eleven hours off ten a.m. on Tuesday. That's eleven p.m. on Monday, U T C.",
    "Step two. Add fourteen hours. One p.m. on Tuesday, U T C.",
    "Step three. Los Angeles in December is U T C minus eight. So take off eight hours. Five a.m. on Tuesday.",
    "There it is. Fourteen hours in the air, but the clocks go back nineteen hours. So you land five hours earlier."],
  label="Back to the hook: the flight", els=[
  (0, "up",  '<div class="mono">To UTC · add the flight · to local time</div>', "Three steps", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">10 am Tue − 11 h = 11 pm Mon UTC</span></div>', "Take eleven hours off", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">+ 14 h = 1 pm Tue UTC</span></div>', "Add fourteen hours", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">− 8 h (Los Angeles is UTC−8)</span></div>', "So take off eight hours", ""),
  (3, "stamp", '<div class="answer">' + hl('5 am Tuesday') + '</div>', "Five a.m. on Tuesday", ""),
  (4, "up",  '<div class="res"><span class="sm">+14 h − 19 h = −5 h</span></div>', "the clocks go back nineteen", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "On that flight you also crossed the International Date Line. It roughly follows the one hundred and eighty degree line of longitude, out in the Pacific Ocean.",
    "It bends in places, so that countries can keep one date.",
    "Cross it going east, from Australia towards America, and you go back a day. That's why Tuesday happened twice.",
    "Cross it going west, coming home, and you skip forward a day.",
    "If you go through U T C, you don't have to think about it. The date looks after itself."],
  label="The International Date Line", els=[
  (0, "up",  '<div class="mono">International Date Line · near 180° longitude</div>', None, ""),
  (2, "pen", '<div class="wl"><span class="pen">going east →&nbsp; ' + hl('back a day') + '</span></div>', "you go back a day", ""),
  (3, "pen", '<div class="wl"><span class="pen">going west ←&nbsp; ' + hl('forward a day') + '</span></div>', "you skip forward", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">go through UTC and the date looks after itself</span></div>', "If you go through", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Changing five a.m. in Los Angeles to U T C, and taking off the eight again.",
    "Los Angeles is behind U T C. So U T C must be later. Add eight. One p.m. Always ask yourself, which place is ahead?",
    "Mistake two. Using plus ten for Sydney in December.",
    "December is daylight saving, so it's plus eleven. When a question gives you a month and a city, check it."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · Los Angeles (UTC−8) to UTC</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('5 am − 8 h = 9 pm') + '</span></div></div>', "taking off the eight", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">5 am + 8 h = 1 pm UTC</span></div></div>', "Add eight", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · Sydney in December</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('UTC+10') + '</span></div></div>', "Using plus ten", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">daylight saving: UTC+11</span></div></div>', "so it's plus eleven", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. A plane leaves Perth, U T C plus eight, at six forty five p.m. on Thursday. It lands in London, U T C plus zero, at four fifteen a.m. on Friday, London time. Part a, how long is the flight? Part b, what time is it in Brisbane, U T C plus ten, when it lands?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Put both times in U T C. Six forty five p.m., take away eight hours, is ten forty five a.m. on Thursday.",
    "London is plus zero, so the landing time is already U T C. Four fifteen a.m. on Friday.",
    "Now count. Ten forty five a.m. to ten forty five p.m. is twelve hours. Then to four fifteen a.m. is five and a half more.",
    "So the flight takes seventeen and a half hours.",
    "Part b. Brisbane is plus ten. Four fifteen a.m., plus ten hours, is two fifteen p.m. on Friday. Done!"],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A plane leaves Perth (UTC+8) at 6:45 pm Thursday and lands in London (UTC+0) at 4:15 am Friday, London time. (a) How long is the flight? (b) What time is it in Brisbane (UTC+10) when it lands?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num("a") + '<span class="pen">leave: 6:45 pm − 8 h = 10:45 am Thu UTC</span></div>', "Six forty five p.m., take", ""),
  (3, "pen", '<div class="wl s">' + GHOST + '<span class="pen">land: 4:15 am Fri UTC</span></div>', "Four fifteen a.m.", ""),
  (4, "pen", '<div class="wl s">' + GHOST + '<span class="pen">12 h + 5 h 30 min</span></div>', "is twelve hours", ""),
  (5, "pen", '<div class="wl s">' + GHOST + '<span class="pen">= ' + hl('17 h 30 min') + '</span></div>', "seventeen and a half", ""),
  (6, "pen", '<div class="wl s">' + num("b") + '<span class="pen">4:15 am + 10 h = ' + hl('2:15 pm Friday') + '</span></div>', "Four fifteen a.m., plus", ""),]))

SCENES.append(dict(padtop=140, beats=[
    "So, fifteen degrees is one hour, and east is ahead. For any flight, change to U T C, add the flying time, then change to local time. And check for daylight saving.",
    "Next in the playlist is right-angled trig, with angles of elevation and depression.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('15° = 1 hour') + '</div>', None, ""),
  (0, "up",  '<div class="srow gap"><span class="eq">east</span><span class="sm">ahead (later time)</span></div>', "east is ahead", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">flights</span><span class="sm">to UTC, add the flight, to local</span></div>', "For any flight", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">summer</span><span class="sm">check for daylight saving (+1 h)</span></div>', "check for daylight saving", ""),
  (1, "stamp", '<div class="tag gap">Next up: Right-angled trig →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Time Zones: How to Land 5 Hours Before You Leave",
    hook="How to calculate time zones in maths using UTC, longitude (15° = 1 hour) and daylight saving. Work out local times, flight arrival times and flight length, with Australian time zones and the International Date Line.",
    chapters=["Landing before you take off", "15° of longitude is one hour", "Example 1: time from longitude",
              "UTC, Australian time zones and daylight saving", "Example 2: a summer phone call", "The Sydney to Los Angeles flight",
              "The International Date Line", "Common mistakes that cost marks", "Exam-style question: Perth to London", "Summary"],
    covered=["Longitude and time: 15° is one hour and 1° is 4 minutes",
             "UTC offsets, and why east is ahead",
             "Australian time zones, and which states use daylight saving",
             "Flight questions in three steps: to UTC, add the flight, to local time",
             "The International Date Line and changing the date"],
    assumes="latitude and longitude",
    problems=[(2, "A is at 135° E and B is at 60° W. It is 8 am Wednesday at A. What time is it at B?"),
              (4, "It is 5:30 pm Friday in Perth in January. What time is it in Brisbane, Adelaide and Sydney?"),
              (5, "A 14-hour flight leaves Sydney at 10 am Tuesday in December. When does it land in Los Angeles (UTC−8)?"),
              (8, "A plane leaves Perth (UTC+8) at 6:45 pm Thursday and lands in London (UTC+0) at 4:15 am Friday, London time. How long is the flight?")],
    tags=["time zones", "time zones maths", "UTC", "daylight saving", "longitude and time", "international date line",
          "australian time zones", "flight time questions", "general maths", "standard maths"],
    hashtags=["maths", "timezones", "generalmaths"],
)
THUMB = dict(title_a="TIME", title_b="ZONES", pen="leave 10 am, land 5 am",
             head="SAME<br><span class=\"hlwrap\">DAY?!<b></b></span>",
             stamp_big="15°", stamp_small="= 1 hour")
SHORTS = [dict(title="How to land 5 hours before you leave", scenes=[0, 5],
               caption_hook="This flight lands before it takes off.")]
