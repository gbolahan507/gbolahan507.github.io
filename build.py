"""Rebuilds every page of devhameed.com: python3 build.py"""
import math
from html import escape
from pathlib import Path
ROOT = Path(__file__).parent
MAIL, GH, LI = "ahabeeblahi1@gmail.com", "https://github.com/gbolahan507", "https://linkedin.com/in/gbolahan507"
PRS = "https://github.com/flutter/flutter/pulls?q=is%3Apr+author%3Agbolahan507+is%3Amerged"

def pr(n, t): return f'<a href="https://github.com/flutter/flutter/pull/{n}">#{n}</a>: {t}'

# slug, title, summary, bullets (HTML), facts
P = [
 ("flutter", "Flutter Framework", "Four pull requests merged into flutter/flutter, the framework itself.",
  ["Removed Material dependencies from widget-layer tests, so they exercise the widget library in isolation.",
   pr(182211, "Remove Material from <code>semantics_keep_alive_offstage_test.dart</code>"),
   pr(182141, "Remove Material from <code>transformed_scrollable_test.dart</code>"),
   pr(181951, "Move the <code>SelectionArea</code> web test from widgets to material"),
   pr(181903, "Refactor <code>autofill_group_test.dart</code> to remove Material")],
  {"Role": "Open-source contributor", "When": "February 2026", "Built with": "Dart, Flutter", "See it": f'<a href="{PRS}">Verify on GitHub</a>'}),
 ("st-nicholas", "St Nicholas Greek Orthodox Church & Shrine", "Donation kiosks and a companion website for visitors to the rebuilt shrine at the World Trade Center in New York.",
  ["Worked across the whole product in a team of three.",
   "Built the touch-screen kiosk app that greets visitors as they enter the shrine.",
   "Built tap-to-pay donations, so visitors can give in seconds.",
   "Built the donor list, with search by name or location.",
   "Built the companion website for visitors."],
  {"Client": "St Nicholas Greek Orthodox Church &amp; National Shrine", "Role": "Developer, team of three", "When": "December 2021 – February 2023", "Where": "New York, USA", "Built with": "Flutter"}),
 ("telemedicine", "Telemedicine Platform", "Two apps, one for patients and one for clinicians, on one shared backend and design system.",
  ["Designed and shipped both apps end to end.",
   "Built HD video consultations, digital prescriptions and lab-result delivery with third-party SDKs and real-time streams.",
   "Owned architecture and engineering standards across both applications."],
  {"Client": "Imani Health and Technology", "Role": "Mobile Developer (Contract)", "When": "2025 – 2026", "Built with": "Flutter, Dart, REST, real-time streams"}),
 ("payments", "Consumer Payments App", "Airtime, data and bill payments, with 10,000+ downloads and 4.8 stars across 189 reviews.",
  ["Built and shipped the app to the App Store and Google Play.",
   "Integrated payment providers over REST and exposed a public JSON API for external integration.",
   "Traced defects from crash reports and store reviews to root cause, protecting stability through growth."],
  {"Client": "Abs Real Digital Services", "Role": "Mobile Developer (Contract)", "When": "2024 – 2025", "Built with": "Flutter, REST, payment SDKs"}),
 ("vegan-kind", "The Vegan Kind", "The iOS and Android apps for the UK’s largest vegan marketplace.",
  ["Sole dedicated mobile engineer on production apps serving 15,000 monthly active shoppers.",
   "Redesigned checkout and payment, lifting completion rate by 18%.",
   "Cut cold-start time by 35% and reduced memory use on low-end Android devices.",
   "Set Clean Architecture and Riverpod as the mobile standard, and automated releases, cutting cycle time by 40%.",
   "The Vegan Kind has since become <a href=\"https://kiuki.com/\">Kiuki</a>, and the app is no longer in the App Store."],
  {"Role": "Senior Mobile Developer", "When": "2023 – 2024", "Built with": "Flutter, Riverpod, DevTools, Codemagic, GitHub Actions"}),
 ("strapt", "Strapt Vending", "A complete vending platform, from concept to public launch in six months.",
  ["Delivered three surfaces: a Flutter kiosk app, a customer website and an admin dashboard.",
   "Built payment and authentication flows across all three.",
   "Integrated REST APIs and third-party SDKs."],
  {"Role": "Mobile Developer", "When": "2021 – 2022", "Built with": "Flutter, Flutter Web, REST"}),
 ("soundscape", "Soundscape", "Audio-first navigation for blind and low-vision people.",
  ["The app uses 3D audio to call out junctions and nearby places as people walk.",
   '<a href="https://github.com/Scottish-Tech-Army/Soundscape-Android/commit/24653832">Added the “Update offline map” button</a>, so people can refresh the maps they rely on without mobile signal.',
   '<a href="https://github.com/Scottish-Tech-Army/Soundscape-Android/pull/912">Proposed a Search button in the search bar</a>, now in review with the team.',
   "Worked to shared code-review standards on software where small defects have real-world consequences."],
  {"Team": "Scottish Tech Army", "Role": "Android Engineer (Volunteer)", "When": "2026 – present", "Built with": "Kotlin, Android", "See it": '<a href="https://github.com/Scottish-Tech-Army/Soundscape-Android">Project on GitHub</a>'}),
 ("fintech", "FinTech Super App", "A multi-currency wallet, investment tracker and expense analytics in one app.",
  ["Spring Boot microservices behind a Flutter client.", "Kafka event streaming between services."],
  {"Role": "Personal project", "Built with": "Java, Spring Boot, Kafka, Flutter", "See it": f'<a href="{GH}/fintech-super-app">Code on GitHub</a>'}),
 ("naija-food", "Naija Food Finder", "Find Nigerian restaurants and African shops across the UK.",
  ["A Flutter app for discovering places to eat and shop.", "Continuous integration on every change."],
  {"Role": "Personal project", "Built with": "Flutter, Dart, CI", "See it": f'<a href="{GH}/naija-food-finder-uk">Code on GitHub</a>'}),
 ("sentry", "Sentry", "A fix merged into Sentry’s Dart and Flutter SDK, which apps use to report crashes and slow code.",
  ["Error reports now give a trace status of “ok” by default, instead of leaving it out.",
   "Kept any status a developer sets themselves, so real failures still show as failures.",
   "Added tests for both cases. The fix shipped in version 10.0.0 of the SDK.",
   '<a href="https://github.com/getsentry/sentry-dart/pull/4035">#4035</a>: Set default trace context status to ok'],
  {"Role": "Open-source contributor", "When": "September 2026", "Built with": "Dart", "See it": '<a href="https://github.com/getsentry/sentry-dart/pull/4035">Verify on GitHub</a>'}),
 ("giveaway", "Giveaway API", "A neighbourhood giveaway service: post things you don’t need, and neighbours claim them.",
  ["Solved the hard part: when two people claim the same sofa at the same moment, exactly one wins and the other is told no.",
   "Proved it with a test that fires two claims at once, and runs on every push against a real Postgres database.",
   "Built sign-up and login with signed tokens, and kept each poster’s contact details hidden until their item is claimed.",
   "Deployed it on AWS with a private database. It runs for demos rather than all the time, to keep costs down."],
  {"Role": "Personal project", "When": "2026, in progress", "Built with": "Java, Spring Boot, PostgreSQL, Docker, AWS", "See it": f'<a href="{GH}/giveaway">Code on GitHub</a>'}),
 ("msc", "MSc Computer Science", "University of Hertfordshire, with a research project on teaching a small AI model chemistry.",
  ["Fine-tuned Microsoft’s Phi-4-mini to predict how molecules behave, training only about 0.1% of the model.",
   "Tested it on three public datasets: crossing the blood-brain barrier, blocking the BACE-1 enzyme, and dissolving in water.",
   "Compared it with a classic random forest model. The tuned model came out slightly ahead on the first, and the random forest stayed ahead on the other two.",
   "Built a demo where anyone can enter a molecule and get a prediction."],
  {"Where": "University of Hertfordshire, UK", "Built with": "Python, PyTorch, LoRA and QLoRA, RDKit", "See it": f'<a href="https://huggingface.co/spaces/Gbolahan507/chemistry-peft-fyp-demo">Try the demo</a><br><a href="{GH}/chemistry-peft-fyp">Code on GitHub</a>'}),
 ("co-splay", "Co-Splay", "A social platform where cosplayers share photos and reels, and fans support them with subscriptions and tips.",
  ["Built fan-facing pages from Figma designs, including creator profiles, the home feed and search.",
   "Built video reels with swipe navigation and autoplay, on phones and desktop.",
   "Built the vault, where fans browse, filter and open the photos and videos they have bought.",
   "Improved subscriptions and tips, so payments are clearer and update straight away."],
  {"Team": "Above Design", "Role": "Full-Stack Developer", "When": "November 2025 – May 2026", "Built with": "Next.js, React, TypeScript, AWS", "See it": '<a href="https://co-splay.com/">Visit co-splay.com</a>'}),
]

# ---------- original artwork ----------
def rect(x, y, w, h, f, r=0, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>'
def circ(x, y, r, f, extra=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {extra}/>'
def path(d, f="none", extra=""): return f'<path d="{d}" fill="{f}" {extra}/>'
def line(d, c, w): return path(d, "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"')
def phone(x, y, w, h, scr): return rect(x+16, y+20, w, h, "#000", 40, 'opacity=".18"') + rect(x, y, w, h, "#11142a", 40) + rect(x+12, y+12, w-24, h-24, scr, 30)

def a_flutter():
    def card(x, y, w, h, inner): return rect(x+8, y+14, w, h, "#02205a", 24, 'opacity=".3"') + rect(x, y, w, h, "#fff", 24) + inner
    s = "".join(circ(400, 400, r, "#fff", f'opacity="{o}"') for r, o in [(560, .05), (430, .07), (300, .09)])
    # phone with the Flutter mark
    s += rect(246, 82, 340, 668, "#02205a", 54, 'opacity=".35"') + rect(230, 62, 340, 668, "#0b1f47", 54) + rect(246, 78, 308, 636, "#f3f9ff", 40) + rect(350, 94, 100, 22, "#0b1f47", 11)
    s += '<g transform="translate(276 214) scale(1.5)">' + path("M37.7 128.9 L9.8 101 L100.4 10.4 H156.2Z", "#54c5f8") + path("M156.2 94 H100.4 L51.6 142.8 L79.5 170.7Z", "#54c5f8") + path("M79.5 170.7 L100.4 191.6 H156.2 L107.4 142.8Z", "#01579b") + path("M51.6 142.8 L79.5 114.9 L107.4 142.8 L79.5 170.7Z", "#29b6f6") + "</g>"
    s += rect(296, 584, 208, 60, "#0a7be0", 30) + rect(350, 607, 100, 14, "#fff", 7)
    # floating widgets
    s += card(52, 172, 232, 104, circ(106, 224, 28, "#ffb84d") + rect(150, 202, 106, 14, "#0b1f47", 7) + rect(150, 230, 74, 12, "#a9bdd8", 6))
    s += card(560, 300, 176, 92, rect(590, 322, 116, 48, "#1cc8a0", 24) + circ(682, 346, 19, "#fff"))
    s += card(46, 506, 226, 128, "".join(rect(x, y, w, 13, c, 6) for x, y, w, c in [(72, 534, 60, "#e0559b"), (142, 534, 98, "#0a7be0"), (92, 562, 84, "#1cc8a0"), (186, 562, 56, "#a9bdd8"), (72, 590, 112, "#ffb84d")]))
    # merged pull request
    s += circ(634, 598, 76, "#02205a", 'opacity=".3"') + circ(626, 586, 76, "#8250df")
    s += line("M600 556 V616 M600 560 Q604 594 652 594", "#fff", 9) + "".join(circ(x, y, 14, "#8250df", 'stroke="#fff" stroke-width="8"') for x, y in [(600, 546), (600, 626), (656, 594)])
    return "#0a6fd8", s
def a_tele():
    s = circ(400, 400, 330, "#17877f") + phone(235, 90, 330, 640, "#f6d9c4")
    s += path("M262 718 V640 Q275 500 400 500 Q525 500 538 640 V690 Q538 718 508 718 H292 Q262 718 262 718Z", "#ffffff")
    s += path("M352 500 L400 575 L448 500 V440 H352Z", "#7a4a34") + circ(400, 385, 82, "#8f5a40") + path("M314 380 Q312 285 400 282 Q488 285 486 380 Q455 330 400 332 Q345 330 314 380Z", "#24160f")
    s += line("M345 520 Q335 610 375 625 M455 520 Q470 580 455 610", "#0d4f4b", 9) + circ(455, 622, 15, "#0d4f4b")
    s += rect(430, 125, 100, 135, "#0d4f4b", 16) + circ(480, 178, 24, "#e9b08c") + path("M443 260 Q445 212 480 212 Q515 212 517 260Z", "#ffc94d")
    return "#0f6b65", s + line("M20 400 H120 L150 330 L185 470 L210 400 H235 M565 400 H620 L650 310 L690 490 L715 400 H790", "#c8fff2", 9)
def a_pay():
    s = "".join(path(f"M{-100+i*150} 800 L{300+i*150} 0 H{360+i*150} L{-40+i*150} 800Z", "#ffc23d", 'opacity=".55"') for i in range(-17, 23))
    s += '<g transform="rotate(-14 400 400)">' + rect(150, 262, 530, 325, "#000", 34, 'opacity=".16"') + rect(135, 240, 530, 325, "#1d1f4b", 34)
    s += line("M572 312 q14 20 0 40 M592 300 q22 32 0 64 M612 288 q30 44 0 88", "#f09cf5", 8) + rect(185, 300, 82, 62, "#e9c46a", 10) + line("M185 331 H267 M226 300 V362", "#a67c23", 3)
    s += "".join(rect(185+i*112, 432, 84, 16, "#8d90cf", 8) for i in range(4)) + rect(185, 490, 170, 14, "#5d60a4", 7) + "</g>"
    for x, y, r in [(150, 640, 74), (650, 160, 60), (610, 665, 92)]:
        s += circ(x+8, y+12, r, "#8f4a00", 'opacity=".3"') + circ(x, y, r, "#ffe08a") + circ(x, y, r*.76, "none", 'stroke="#d98e04" stroke-width="7"') + line(f"M{x-r*.3} {y} L{x-r*.05} {y+r*.25} L{x+r*.35} {y-r*.25}", "#d98e04", 10)
    return "#f59e1b", s
def a_shrine():
    b = [(-2350+i*150, 250+(i*137) % 260, 118) for i in range(38)]
    s = "".join(rect(x, y, w, 800-y, "#1b2a52") + "".join(rect(x+18+c*30, y+28+k*44, 14, 20, "#f3c969", 0, f'opacity="{.75 if (x+c*5+k*3) % 4 == 0 else .13}"') for c in range(3) for k in range(9)) for x, y, w in b)
    s += circ(400, 400, 300, "#ffdf8e", 'opacity=".13"') + circ(400, 400, 245, "#ffdf8e", 'opacity=".16"')
    s += rect(-2400, 690, 5600, 110, "#0c1430") + rect(215, 385, 370, 305, "#ffeebb") + path("M205 390 C205 250 300 190 400 190 C500 190 595 250 595 390Z", "#fff6d6")
    s += "".join(line(f"M400 192 Q{400+d*.85} 235 {400+d} 388 V690", "#e2b758", 4) for d in range(-160, 161, 40))
    s += rect(200, 380, 400, 20, "#f4cf7c", 8) + rect(130, 440, 118, 250, "#d9dce8") + rect(552, 440, 118, 250, "#d9dce8")
    s += "".join(rect(x, 470+i*42, 118, 7, "#b98a7e") for x in (130, 552) for i in range(5))
    s += path("M345 690 V585 Q345 525 400 525 Q455 525 455 585 V690Z", "#8a5a1f") + line("M400 540 V690", "#5f3b10", 4) + line("M400 190 V112 M374 140 H426", "#fff6d6", 9)
    return "#101a3a", s + rect(105, 690, 590, 22, "#eef0f7") + rect(75, 712, 650, 22, "#c9cede")
def leaf(x, y, sc, rot, c, v): return f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})">' + path("M0 0 C-95 -70 -85 -210 0 -290 C85 -210 95 -70 0 0Z", c) + line("M0 0 V-240 M0 -60 L-42 -105 M0 -60 L42 -105 M0 -120 L-42 -165 M0 -120 L42 -165", v, 5) + "</g>"
def a_vegan():
    s = circ(400, 330, 270, "#f7d154")
    for x, y, sc, r, c in [(300, 480, 1.15, -38, "#1f6b3a"), (500, 480, 1.15, 38, "#2c8a4b"), (400, 470, 1.35, 0, "#3fae63"), (350, 490, .95, -17, "#69c97f"), (455, 490, .95, 18, "#1f6b3a")]: s += leaf(x, y, sc, r, c, "#d9f5c9")
    s += circ(265, 455, 62, "#e5482f") + circ(540, 455, 58, "#7b2d6b") + path("M170 470 H630 L585 700 Q580 725 555 725 H245 Q220 725 215 700Z", "#c98a4b")
    s += "".join(line(f"M{190+i*10} {530+i*48} H{610-i*10}", "#9a6230", 6) for i in range(4)) + "".join(line(f"M{250+i*60} 478 L{270+i*52} 718", "#9a6230", 6) for i in range(6))
    return "#e9f3dc", s + rect(150, 455, 500, 34, "#e0a868", 17)
def a_strapt():
    s = "".join(circ(20+i*42+(j % 2)*21, 18+j*37, 16.5, ["#2438c9", "#1d2fb0", "#3a52ea"][(i*7+j*3) % 3]) for j in range(23) for i in range(-57, 76))
    s += rect(262, 92, 310, 650, "#060a33", 60, 'opacity=".45"') + rect(240, 75, 310, 650, "#f4f5fb", 60) + rect(262, 97, 266, 330, "#a9c5ea", 42)
    s += path("M262 330 L450 97 H500 L262 395Z", "#d9e8fb") + path("M240 725 V500 Q395 390 550 500 V665 Q550 725 490 725 H300 Q240 725 240 665Z", "#ef5a8c")
    cells = ["1110111", "1010101", "1110111", "0001000", "1101011", "0110110", "1101001"]
    s += rect(340, 492, 110, 110, "#fff", 10) + "".join(rect(350.5+c*13, 501+r*13, 13, 13, "#171d3a") for r, row in enumerate(cells) for c, v in enumerate(row) if v == "1")
    return "#0d1670", s + rect(290, 635, 210, 56, "#5c1236", 16) + rect(345, 648, 100, 28, "#fff", 14)
def a_sound():
    s = line("M-2400 1235 L3200 -165 M130 -20 L330 820 M560 -20 L640 820 M-2400 503 L3200 -163", "#4a2f7d", 46)
    for i, r in enumerate([330, 265, 200, 135]): s += circ(400, 420, r, "none", f'stroke="{["#7a4fd0", "#a06bf0", "#cf8cff", "#ffb3e6"][i]}" stroke-width="{12+i*3}" opacity=".95"')
    s += path("M400 420 L285 110 Q400 60 515 110Z", "#ffe27a", 'opacity=".28"') + circ(400, 420, 74, "#fff") + path("M400 372 L434 458 L400 438 L366 458Z", "#2b1755")
    for x, y, c in [(400, 155, "#ffe27a"), (655, 350, "#69e6d2"), (190, 580, "#ff8a7a")]: s += circ(x, y, 32, c) + circ(x, y, 12, "#2b1755")
    return "#2b1755", s
def iso(x, y, w, h, a, b, c):
    d = w/2
    return path(f"M{x} {y-h} l{w} {d} l{-w} {d} l{-w} {-d}Z", a) + path(f"M{x-w} {y-h+d} l{w} {d} v{h} l{-w} {-d}Z", b) + path(f"M{x+w} {y-h+d} l{-w} {d} v{h} l{w} {-d}Z", c)
def a_fin():
    s = path("M400 330 L760 510 L400 690 L40 510Z", "#e4553f")
    for x, y, h, k in [(400, 385, 270, 0), (270, 450, 130, 1), (530, 450, 190, 2), (400, 515, 90, 3)]:
        s += iso(x, y, 78, h, *[("#fff3e6", "#ffc9a8", "#f5a17c"), ("#7fe0d3", "#35a89a", "#1f7f74"), ("#ffd970", "#e8ab2c", "#bd8213"), ("#8e8bff", "#5a55d6", "#3b379e")][k])
    return "#ff7a5c", s + line("M80 250 L215 190 L320 225 L470 95 L600 130 L725 50", "#fff3e6", 12) + "".join(circ(x, y, 15, "#171d3a") for x, y in [(215, 190), (320, 225), (470, 95), (600, 130)])
def a_naija():
    s = "".join(rect(x, y, 116, 116, c, 12) for x, y, c in [(30, 40, "#2b9a62"), (30, 190, "#26915b"), (180, 40, "#26915b"), (520, 40, "#2b9a62"), (670, 190, "#26915b"), (670, 40, "#2b9a62"), (30, 640, "#2b9a62"), (180, 640, "#26915b"), (520, 640, "#2b9a62"), (670, 490, "#26915b"), (670, 640, "#2b9a62"), (30, 490, "#26915b")])
    s += '<ellipse cx="400" cy="722" rx="120" ry="24" fill="#0d4f30" opacity=".5"/>' + path("M400 720 C300 580 170 480 170 320 A230 230 0 0 1 630 320 C630 480 500 580 400 720Z", "#fff6e5") + circ(400, 318, 182, "#0f5e39")
    s += path("M262 330 Q280 215 350 238 Q400 190 452 236 Q520 215 538 330Z", "#f0562b")
    s += "".join(circ(x, y, 9, "#ffc05a") for x, y in [(310, 285), (345, 262), (385, 290), (420, 250), (455, 292), (495, 278), (360, 312), (430, 315)])
    s += line("M330 262 q16 -14 30 0 M462 256 q14 14 28 4", "#2f8a3e", 9) + path("M246 325 H554 Q548 445 400 450 Q252 445 246 325Z", "#ffd36a")
    return "#1f7f4e", s + line("M285 372 L320 402 L355 372 L390 402 L425 372 L460 402 L495 372", "#c4561d", 9)
def a_sentry():
    s = "".join(circ(400, 400, r, "#fff", f'opacity="{o}"') for r, o in [(520, .04), (390, .06)])
    s += rect(92, 172, 640, 480, "#120a24", 34, 'opacity=".45"') + rect(80, 152, 640, 480, "#fbf9ff", 34) + path("M80 224 V186 Q80 152 114 152 H686 Q720 152 720 186 V224Z", "#e4dcf7")
    s += "".join(circ(122+i*34, 188, 10, c) for i, c in enumerate(["#f2637e", "#ffc24d", "#3ccf91"]))
    # a trace: one bar per piece of work
    for i, (x, w, c) in enumerate([(120, 550, "#6a4fc4"), (150, 250, "#e1567c"), (190, 170, "#f6a04d"), (410, 220, "#3ab8c9"), (450, 130, "#8d74e0")]):
        s += line(f"M120 {278+i*66} H680", "#eee8fa", 2) + rect(x, 262+i*66, w, 32, c, 10)
    s += circ(634, 626, 92, "#120a24", 'opacity=".35"') + circ(626, 612, 92, "#2fbf83") + line("M584 614 L614 646 L672 580", "#fff", 18)
    return "#35215c", s
def a_give():
    s = rect(-2400, 600, 5600, 200, "#e9b48f") + circ(400, 360, 290, "#fff", 'opacity=".22"')
    # sofa
    s += '<ellipse cx="400" cy="668" rx="300" ry="20" fill="#7d3b2a" opacity=".3"/>' + rect(178, 610, 26, 52, "#6b3524", 6) + rect(596, 610, 26, 52, "#6b3524", 6)
    s += rect(170, 330, 460, 240, "#1f7a78", 54) + rect(196, 452, 206, 110, "#2f9c98", 26) + rect(400, 452, 206, 110, "#2f9c98", 26) + rect(140, 540, 520, 84, "#18625f", 26)
    s += rect(108, 420, 100, 204, "#258a87", 46) + rect(592, 420, 100, 204, "#258a87", 46)
    # ribbon
    s += rect(374, 330, 52, 294, "#ffd15c") + path("M400 330 C330 230 235 250 262 306 C280 342 350 338 400 330Z", "#ffd15c") + path("M400 330 C470 230 565 250 538 306 C520 342 450 338 400 330Z", "#ffd15c") + circ(400, 326, 30, "#efb52e")
    # two claims, one winner
    for x, c, d in [(170, "#2fae6b", "M140 190 L162 214 L204 166"), (630, "#d9455f", "M606 166 L654 214 M654 166 L606 214")]:
        s += path(f"M{x-28} 240 L{x+(26 if x < 400 else -26)} 296 L{x+28} 240Z", "#fff") + circ(x, 190, 72, "#fff") + circ(x, 190, 56, c) + line(d, "#fff", 13)
    return "#f7936f", s
def a_msc():
    A = {"a": (400, 330), "b": (513, 395), "c": (513, 525), "d": (400, 590), "e": (287, 525), "f": (287, 395), "g": (640, 330), "h": (160, 590), "i": (640, 610)}
    s = circ(400, 440, 320, "#fff", 'opacity=".06"') + circ(400, 440, 230, "#fff", 'opacity=".07"')
    for p, q in ["ab", "bc", "cd", "de", "ef", "fa", "bg", "eh", "ci"]: s += line(f"M{A[p][0]} {A[p][1]} L{A[q][0]} {A[q][1]}", "#d9c8f2", 16)
    s += line("M400 366 L482 413 M482 508 L400 555 M318 508 V413", "#d9c8f2", 8)
    for k, (x, y) in A.items():
        c = {"g": "#ff7d8c", "h": "#55d6be", "i": "#ffd15c"}.get(k, "#fff"); s += circ(x, y, 42 if k in "ghi" else 30, c)
    # mortarboard
    s += path("M300 210 V282 Q400 338 500 282 V210Z", "#120a2e") + path("M400 92 L620 186 L400 280 L180 186Z", "#23154d") + path("M400 92 L620 186 L400 280 L180 186Z", "none", 'stroke="#8f6fd6" stroke-width="5" stroke-linejoin="round"')
    s += line("M400 186 L572 214 V296", "#ffd15c", 7) + circ(400, 186, 11, "#ffd15c") + path("M558 292 H586 L594 350 H550Z", "#ffd15c")
    return "#5b2a86", s
def a_cosplay():
    def star(x, y, k, c): return path(f"M{x} {y-k} Q{x+k*.14} {y-k*.14} {x+k} {y} Q{x+k*.14} {y+k*.14} {x} {y+k} Q{x-k*.14} {y+k*.14} {x-k} {y} Q{x-k*.14} {y-k*.14} {x} {y-k}Z", c)
    s = "".join(path(f"M400 420 L{400+1500*math.cos(a*math.pi/12):.0f} {420+1500*math.sin(a*math.pi/12):.0f} L{400+1500*math.cos((a+1)*math.pi/12):.0f} {420+1500*math.sin((a+1)*math.pi/12):.0f}Z", "#fff", 'opacity=".09"') for a in range(0, 24, 2))
    # two photo cards behind the mask
    s += '<g transform="rotate(-13 250 330)">' + rect(120, 150, 270, 350, "#4a0d3c", 26, 'opacity=".25"') + rect(108, 134, 270, 350, "#fff", 26) + rect(128, 154, 230, 250, "#54d3e6", 14) + rect(128, 424, 130, 18, "#d7cfe6", 9) + "</g>"
    s += '<g transform="rotate(13 550 330)">' + rect(434, 150, 270, 350, "#4a0d3c", 26, 'opacity=".25"') + rect(422, 134, 270, 350, "#fff", 26) + rect(442, 154, 230, 250, "#ffcf4d", 14) + rect(442, 424, 130, 18, "#d7cfe6", 9) + "</g>"
    # hero mask
    s += path("M150 400 Q150 340 220 350 Q320 362 400 400 Q480 362 580 350 Q650 340 650 400 C650 540 590 620 500 610 C445 604 430 560 400 560 C370 560 355 604 300 610 C210 620 150 540 150 400Z", "#4a0d3c", 'opacity=".35" transform="translate(10 16)"')
    s += path("M150 400 Q150 340 220 350 Q320 362 400 400 Q480 362 580 350 Q650 340 650 400 C650 540 590 620 500 610 C445 604 430 560 400 560 C370 560 355 604 300 610 C210 620 150 540 150 400Z", "#3a1766")
    s += path("M215 470 Q285 425 350 490 Q285 535 215 470Z", "#fff") + path("M585 470 Q515 425 450 490 Q515 535 585 470Z", "#fff") + path("M400 400 L424 452 L400 504 L376 452Z", "#ffcf4d")
    # a like
    s += circ(622, 640, 74, "#4a0d3c", 'opacity=".3"') + circ(614, 628, 74, "#fff") + path("M614 668 C560 630 566 590 592 590 Q608 590 614 606 Q620 590 636 590 C662 590 668 630 614 668Z", "#ef3f73")
    return "#e8447f", s + star(150, 640, 46, "#ffcf4d") + star(215, 712, 24, "#fff") + star(400, 90, 34, "#fff")
ART = dict(zip([p[0] for p in P], [a_flutter, a_shrine, a_tele, a_pay, a_vegan, a_strapt, a_sound, a_fin, a_naija, a_sentry, a_give, a_msc, a_cosplay]))
# Home page sections, newest first in each; add a slug here to bring a project back.
GROUPS = [("Professional", ["co-splay", "vegan-kind", "st-nicholas", "strapt"]), ("Backend", ["giveaway"]), ("Projects", ["soundscape", "sentry", "flutter"])]
SHOW = [k for _, g in GROUPS for k in g] + ["msc"]  # the MSc page is linked from About, not the home page
P = [p for k in SHOW for p in P if p[0] == k]
ART = {k: v for k, v in ART.items() if k in SHOW}

# ---------- photos ----------
# slug: tile, banner images, gallery (file, caption, width, height), credit. Projects not listed use the artwork.
PHOTOS = {"co-splay": {
  "tile": "tile.jpg",
  "banner": [("banner.jpg", "The Co-Splay home page")],
  "gallery": [("home.jpg", "Home page", 780, 1560), ("explore.jpg", "Explore and search", 780, 1560), ("profile.jpg", "Creator profile", 780, 1560), ("signup.jpg", "Sign-up", 780, 1560)],
  "credit": '<a href="https://co-splay.com/">Co-Splay</a> as it looks in January 2027. I worked on it with the Above Design team.'},
 "vegan-kind": {
  "tile": "tile.jpg",
  "banner": [("banner.jpg", "Jars of oats, lentils and seeds")],
  "gallery": [("home.jpg", "Kiuki website: home", 780, 1386), ("category.jpg", "Kiuki website: departments", 780, 1386), ("best.jpg", "Kiuki website: best sellers", 780, 1386), ("product.jpg", "Kiuki website: product", 780, 1386)],
  "credit": 'These images show the <a href="https://kiuki.com/">Kiuki website</a> today, not the app I built for The Vegan Kind.'},
 "strapt": {
  "tile": "tile.jpg",
  "banner": [("machine.jpg", "A Strapt vending machine on a tiled wall"), ("phone.jpg", "A customer using a phone beside a Strapt machine"), ("collect.jpg", "A customer collecting a product from the machine")],
  "gallery": [('scan.jpg', 'Scan the code', 787, 1400), ('choose.jpg', 'Choose a product', 717, 1400), ('signin.jpg', 'Sign in', 787, 1400), ('vending.jpg', 'Vending', 787, 1400), ('success.jpg', 'Ready to collect', 789, 1400), ('collect.jpg', 'Collecting from the machine', 933, 1400)],
  "credit": 'Product and technology led by <a href="https://seth-lemoine.squarespace.com/work/strapt">Seth Lemoine</a>.'},
 "st-nicholas": {
  "tile": "tile.jpg",
  "banner": [("outside.jpg", "The shrine from outside, with its lit windows"), ("tile.jpg", "The donation kiosk in the shrine lobby"), ("inside.jpg", "The painted interior of the shrine")],
  "gallery": [("kiosk.jpg", "The kiosk in the lobby", 1050, 1400), ("kiosk-map.jpg", "Supporters map on site", 1050, 1400), ("welcome.jpg", "Welcome screen", 787, 1400), ("supporters.jpg", "Where supporters are from", 787, 1400), ("search.jpg", "Donor search", 787, 1400), ("payment.jpg", "Insert or tap to pay", 787, 1400)],
  "credit": 'Project led by <a href="https://seth-lemoine.squarespace.com/work/st-nicholas">Seth Lemoine</a>.'}}
def tile(s): return f"photos/{s}/{PHOTOS[s]['tile']}" if s in PHOTOS else f"art/{s}.svg"
def banner(s):
    if s not in PHOTOS: return f'<div class="hero"><img src="../art/{s}.svg" alt=""></div>'
    return f'<div class="hero {"trio" if len(PHOTOS[s]["banner"]) == 3 else "single"}">' + "".join(f'<img src="../photos/{s}/{f}" alt="{a}">' for f, a in PHOTOS[s]["banner"]) + "</div>"
def gallery(s):
    if s not in PHOTOS: return ""
    figs = "".join(f'<figure style="flex:{w/h:.4f} 1 0"><a href="../photos/{s}/{f}"><img src="../photos/{s}/{f}" alt="{c}" width="{w}" height="{h}" loading="lazy"></a><figcaption>{c}</figcaption></figure>' for f, c, w, h in PHOTOS[s]["gallery"])
    return f'\n<section class="gallery" aria-label="Project images">{figs}</section>\n<p class="credit">{PHOTOS[s]["credit"]}</p>'

# ---------- pages ----------
def page(path, title, desc, theme, current, main, up=""):
    def nav(href, label): return f'<a href="{up}{href}"{" aria-current=\"page\"" if label == current else ""}>{label}</a>'
    url = "https://devhameed.com/" + ("" if path == "index.html" else path)
    (ROOT/path).write_text(f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="https://devhameed.com/portrait.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bellefair&family=EB+Garamond:wght@400;600&display=swap">
<link rel="stylesheet" href="{up}style.css">
</head>
<body class="{theme}">
<a class="skip" href="#main">Skip to content</a>
<header><nav aria-label="Main">{nav("index.html", "Work")}{nav("about.html", "About")}</nav><a class="name" href="{up}index.html">Hameed Habeeblahi</a></header>
<main id="main">
{main}
</main>
<footer><div><p><a href="mailto:{MAIL}">{MAIL}</a></p><p><a href="{up}cv.pdf">CV (PDF)</a></p></div><div class="r"><p><a href="{LI}">LinkedIn</a></p><p><a href="{GH}">GitHub</a></p><p>© 2027 Hameed Habeeblahi</p></div></footer>
</body>
</html>
''')

for slug, fn in ART.items():
    bg, body = fn()
    (ROOT/f"art/{slug}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800">{rect(-2400, 0, 5600, 800, bg)}{body}</svg>')

def tiles(g):
    return "\n".join(f'<li><a href="work/{s}.html"><div class="pic"><img src="{tile(s)}" alt="" width="800" height="800"></div><div><h3>{escape(t)}</h3>{f"<p>{escape(l)}</p>" if len(g) == 1 else ""}</div></a></li>' for s, t, l, *_ in P if s in g)
def group(n, g): return f'<section class="group"><h2>{n}</h2><ul class="grid{" solo" if len(g) == 1 else ""}">{tiles(g)}</ul></section>'
page("index.html", "Hameed Habeeblahi, Flutter Engineer", "Flutter engineer and Flutter framework contributor. Selected mobile work.", "dark", "Work", f'<h1 class="skip">Selected work by Hameed Habeeblahi, Flutter engineer</h1>\n{group(*GROUPS[0])}<div class="pair">{group(*GROUPS[1])}{group(*GROUPS[2])}</div>')

for i, (s, t, lede, pts, facts) in enumerate(P):
    a, b = P[i-1], P[(i+1) % len(P)]
    lis = "".join(f"<li>{x}</li>" for x in pts)
    dl = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in facts.items())
    page(f"work/{s}.html", f"{t}, Hameed Habeeblahi", lede, "light", "Work", f'''{banner(s)}
<article class="case"><h1>{escape(t)}</h1><p class="lede">{lede}</p><div class="cols"><ul>{lis}</ul><dl>{dl}</dl></div></article>{gallery(s)}
<nav class="next" aria-label="More work"><a href="{a[0]}.html">← {escape(a[1])}</a><a href="{b[0]}.html">{escape(b[1])} →</a></nav>''', "../")

WORK = [("Mobile", "iOS and Android apps in Flutter, from the first screen to App Store and Google Play release. I also work in native Android with Kotlin, and handle platform-specific integrations where an app needs them."),
 ("Backend", "Java and Spring Boot services with PostgreSQL, including authentication, security, and the APIs that apps depend on. I design the API contract as well as implement it."),
 ("Web", "Customer-facing websites and admin dashboards in Flutter Web, and web apps in Next.js where that’s the better fit."),
 ("Kiosks", "Touch-screen applications for public spaces, including donation kiosks and vending machines. These are built for reliability in the field: unattended operation, connection monitoring, and physical hardware integration."),
 ("Cloud", "Firebase, Docker, and AWS, with automated testing and release pipelines. I set up CI/CD so deploys are repeatable rather than manual."),
 ("Open source", "Contributions to the Flutter framework, Flutter’s official packages, and Sentry’s Dart and Flutter SDK.")]
def rows(x): return "".join(f"<h3>{a}</h3><p>{b}</p>" for a, b in x)
page("about.html", "About, Hameed Habeeblahi", "Mobile and backend software engineer based in Luton, UK, building Flutter apps and Java (Spring Boot) services.", "light", "About", f'''<div class="intro"><div><p>Mobile and Backend Software Engineer</p><h1>Hameed Habeeblahi</h1></div><img src="portrait.jpg" alt="Portrait of Hameed Habeeblahi" width="560" height="560"></div>
<div class="about"><div>
<p>About</p>
<h2>I build software that ships: mobile, web, and backend.</h2>
<p>I’ve been doing this for five years now, and I’ve worked across fintech, marketplaces, and plenty of other things besides. A lot of that time I’ve been the only mobile engineer on the team, which meant owning the whole thing: API design, the Flutter apps for iOS and Android, and getting them through the App Store and Google Play. I also build web apps in Next.js (<a href="work/co-splay.html" style="white-space:nowrap">Co-Splay</a> is one of them) and backend services in Java with Spring Boot. Whatever the product needs, I’ll own it from first commit to live users.</p>
<p>I don’t just use Flutter. I help improve it. <a href="{PRS}">Four of my changes</a> are in the Flutter framework itself, <a href="https://github.com/flutter/packages/pull/12967">one</a> is in Flutter’s official packages, and <a href="https://github.com/getsentry/sentry-dart/pull/4035">one</a> is in Sentry’s Dart and Flutter SDK. I genuinely enjoy open source; it’s how I make the tools everyone else relies on a bit better.</p>
<p><a href="work/msc.html">MSc in Computer Science</a> (Distinction), University of Hertfordshire.</p>
<p>I’m based in Luton, 25 minutes from London by train. Available now for permanent roles, and happy to relocate to Greater Manchester for the right team.</p>
<p>At the end of the day, I care about one thing: shipping things that work, at the scale they need to work.</p></div>
<section><p>My work falls into six areas:</p>{rows(WORK)}</section>
</div>''')
print("built", len(P) + 2, "pages")
