"""De Moivre's theorem (SCX04)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SCX04"
TITLE = "De Moivre's theorem"
FOOTER = "Complex numbers"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['Work out one plus i, to the power of eight.', 'So you expand eight brackets, right?', "No. It takes one line, and the answer is sixteen. By the end of this video you'll raise any complex number to any whole number power with De Moivre's theorem."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · complex numbers</div>', None, ''),
  (0, 'pen', '<div class="pen big">(1 + i)⁸ = ?</div>', 'to the power', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">expand 8 brackets<i></i></span></div>', 'eight brackets', ''),
  (2, 'stamp', '<div class="tag">= 16</div>', 'answer is sixteen', ''),]))
SCENES.append(dict(padtop=60, beats=['Write the number in polar form, r cis theta.', 'Then to raise it to a whole number power n, raise the modulus to the power n, and multiply the argument by n.'],
  label="De Moivre's theorem", els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">z = r cis θ</span></div>', 'polar form', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">z<sup>n</sup> = r<sup>n</sup> cis nθ</span></div>', 'raise the modulus', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">for any whole number n ≥ 1</span></div>', 'multiply the argument', ''),]))
SCENES.append(dict(padtop=50, beats=['One plus i has modulus root two and argument pi on four.', 'Root two to the power eight is sixteen. Eight times pi on four is two pi.', 'Sixteen cis two pi is just sixteen.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">1 + i = √2 cis (π/4)</span></div>', 'modulus root two', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">(√2)⁸ = 16</span></div>', 'is sixteen', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">8 × π/4 = 2π</span></div>', 'Eight times', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">16 cis 2π = <span class="hlwrap"><span class="hlbar"></span>16</span></span></div>', 'just sixteen', ''),]))
SCENES.append(dict(padtop=60, beats=['Why is it true? Multiplying complex numbers multiplies the moduli and adds the arguments.', 'By induction: it is clearly true for n equals one. If it works for k, multiply once more by cis theta.', 'The argument becomes k theta plus theta, which is k plus one, times theta.'],
  label='Why it works', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">multiply: add the arguments</span></div>', 'adds the arguments', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">assume (cis θ)<sup>k</sup> = cis kθ</span></div>', 'works for k', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">× cis θ</span></div>', 'once more', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">= <span class="hlwrap"><span class="hlbar"></span>cis (k + 1)θ</span></span></div>', 'k theta plus', ''),]))
SCENES.append(dict(padtop=60, beats=['De Moivre also builds trig identities. Take cos theta plus i sine theta, and square it two ways.', "De Moivre says it's cos two theta plus i sine two theta.", 'Expanding gives cos squared minus sine squared, plus two i sine cos.', 'Match the real and imaginary parts, and you have both double angle formulas.'],
  label='Trig identities', els=[
  (0, 'up', '<div class="mono">(cos θ + i sin θ)²</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">= cos 2θ + i sin 2θ</span></div>', 'cos two theta', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">= cos²θ − sin²θ + 2i sin θ cos θ</span></div>', 'cos squared', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">cos 2θ = cos²θ − sin²θ</span></div>', 'real and', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">sin 2θ = 2 sin θ cos θ</span></div>', 'you have both', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Multiplying the modulus by the power.', 'The modulus is raised to the power. Only the argument is multiplied.', 'Mistake two. Powering each part separately.', 'Convert to polar form first.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · the modulus</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">|z| = 2: |z⁶| = 6 × 2<i></i></span></span></div></div>', 'by the power', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">|z| = 2: |z⁶| = 2⁶</span></div></div>', 'raised to the power', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · Cartesian form</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">(1 + i)⁸ = 1⁸ + i⁸<i></i></span></span></div></div>', 'each part', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(√2 cis π/4)⁸</span></div></div>', 'polar form first', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. Find one minus i, to the power of six, in Cartesian form.", 'Pause the video and have a go first.', 'Welcome back. The modulus is root two and the argument is negative pi on four.', 'Root two to the six is eight. Six times the argument is negative three pi on two.', 'That angle points straight up, so the answer is eight i.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Find (1 − i)⁶ in Cartesian form.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">1 − i = √2 cis (−π/4)</span></div>', 'modulus is', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">(√2)⁶ = 8</span></div>', 'is eight', ''),
  (3, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">8 cis (−3π/2)</span></div>', 'Six times', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">= <span class="hlwrap"><span class="hlbar"></span>8i</span></span></div>', 'straight up', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Convert to polar form. Power the modulus. And multiply the argument.', 'Next up is vectors in three dimensions.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">r cis θ</span><span class="sm">polar first</span></div>', 'polar form', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">r<sup>n</sup></span><span class="sm">modulus</span></div>', 'Power the modulus', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">nθ</span><span class="sm">argument</span></div>', 'multiply the argument', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Vectors in 3D →</div>', None, ''),]))
YT = dict(title="De Moivre's Theorem: Powers of Complex Numbers",
    hook="Using De Moivre's theorem for powers of complex numbers, why it works by induction, and building trig identities.",
    chapters=['A big power', "De Moivre's theorem", 'Back to the hook', 'Why it works', 'Trig identities', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=["De Moivre's theorem", 'Powers of complex numbers', 'Double angle identities'],
    assumes='Polar form of complex numbers',
    problems=[(0, 'Work out (1 + i)^8.'), (6, 'Find (1 - i)^6 in Cartesian form.')],
    tags=["de moivre's theorem", 'complex numbers', 'powers of complex numbers', 'polar form', 'trig identities', 'specialist maths', 'cis'],
    hashtags=['maths', 'specialistmaths', 'complexnumbers'])
THUMB = dict(title_a="DE MOIVRE'S ", title_b='THEOREM', pen='(1 + i)⁸ = ?', head='ONE <span class="hlwrap">LINE<b></b></span>', stamp_big='16', stamp_small='the answer')
SHORTS = [dict(title='(1+i)^8 in one line #maths', scenes=[0, 1, 2, 3], caption_hook='No brackets needed.')]
