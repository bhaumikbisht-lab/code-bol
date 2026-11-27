#!/usr/bin/env python3
"""Generate the Code Bol pitch deck PDF.

Reproducible build: run with the venv in this directory, e.g.
    .venv/bin/python generate_deck.py
Output: Code-Bol-Pitch-Deck.pdf (9 pages, text-heavy, selectable text).

No API keys, tokens or secrets are used or embedded anywhere.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    HRFlowable, KeepTogether,
)

OUT = "Code-Bol-Pitch-Deck.pdf"

# Palette: deep teal + warm amber accent, dark text on white.
TEAL = HexColor("#0F4C5C")
AMBER = HexColor("#E36414")
DARK = HexColor("#1B1B1B")
GREY = HexColor("#555555")
LIGHT = HexColor("#F2F5F5")
RULE = HexColor("#C9D6D6")

PAGE_W, PAGE_H = A4
MARGIN = 20 * mm

sTitle = ParagraphStyle("Title", fontName="Helvetica-Bold", fontSize=34,
                        leading=40, textColor=TEAL, alignment=TA_LEFT)
sSubtitle = ParagraphStyle("Subtitle", fontName="Helvetica", fontSize=15,
                           leading=21, textColor=DARK, alignment=TA_LEFT)
sTagline = ParagraphStyle("Tagline", fontName="Helvetica-Bold", fontSize=13,
                          leading=18, textColor=AMBER, alignment=TA_LEFT)
sH1 = ParagraphStyle("H1", fontName="Helvetica-Bold", fontSize=22,
                     leading=27, textColor=TEAL, alignment=TA_LEFT)
sKicker = ParagraphStyle("Kicker", fontName="Helvetica-Bold", fontSize=10,
                         leading=13, textColor=AMBER, alignment=TA_LEFT)
sBody = ParagraphStyle("Body", fontName="Helvetica", fontSize=11.5,
                       leading=17, textColor=DARK, alignment=TA_LEFT,
                       spaceAfter=8)
sBullet = ParagraphStyle("Bullet", parent=sBody, leftIndent=14,
                         bulletIndent=4, spaceAfter=6)
sSmall = ParagraphStyle("Small", fontName="Helvetica", fontSize=10,
                        leading=14, textColor=GREY, alignment=TA_LEFT)
sCenter = ParagraphStyle("Center", parent=sBody, alignment=TA_CENTER)
sQuote = ParagraphStyle("Quote", fontName="Helvetica-Bold", fontSize=16,
                        leading=22, textColor=TEAL, alignment=TA_CENTER)


def header_footer(canvas, doc):
    canvas.saveState()
    # Top accent bar on every page except the title page.
    if doc.page > 1:
        canvas.setFillColor(TEAL)
        canvas.rect(0, PAGE_H - 8 * mm, PAGE_W, 8 * mm, stroke=0, fill=1)
        canvas.setFillColor(HexColor("#FFFFFF"))
        canvas.setFont("Helvetica-Bold", 9)
        canvas.drawString(MARGIN, PAGE_H - 5.6 * mm, "CODE BOL")
        canvas.setFont("Helvetica", 9)
        canvas.drawRightString(PAGE_W - MARGIN, PAGE_H - 5.6 * mm,
                               "Voice-first Python learning")
    # Footer with page number on every page.
    canvas.setFillColor(GREY)
    canvas.setFont("Helvetica", 9)
    canvas.drawString(MARGIN, 13 * mm,
                      "Code Bol  |  Team \"The Traingle\"  |  November 2026")
    canvas.drawRightString(PAGE_W - MARGIN, 13 * mm, f"{doc.page} / 9")
    canvas.restoreState()


def h1(kicker, title):
    return [Paragraph(kicker.upper(), sKicker),
            Paragraph(title, sH1),
            Spacer(1, 3 * mm),
            HRFlowable(width="100%", thickness=1.2, color=AMBER,
                       spaceAfter=5 * mm, spaceBefore=0)]


def p(text):
    return Paragraph(text, sBody)


def b(text):
    return Paragraph(text, sBullet, bulletText="\u2022")


story = []

# ---------------------------------------------------------------- Page 1: Title
story += [
    Spacer(1, 26 * mm),
    Paragraph("VOICE-FIRST PYTHON LEARNING", sTagline),
    Spacer(1, 6 * mm),
    Paragraph("Code Bol", ParagraphStyle(
        "BigTitle", parent=sTitle, fontSize=52, leading=56)),
    Spacer(1, 3 * mm),
    Paragraph("Bol ke seekho. Speak it. Code it.", ParagraphStyle(
        "BigTag", parent=sTagline, fontSize=17, leading=22)),
    Spacer(1, 6 * mm),
    HRFlowable(width="100%", thickness=2, color=AMBER, spaceAfter=6 * mm),
    Paragraph("Voice-first Python learning for Bharat\u2019s Tier-2/3 "
              "engineering students.", sSubtitle),
    Spacer(1, 4 * mm),
    Paragraph("Code Bol lets a student speak a programming problem in "
              "Hindi, Marathi or Hinglish \u2014 in about ten seconds \u2014 "
              "and get back working Python code, explained line by line in "
              "the same language they spoke in.", sBody),
    Spacer(1, 10 * mm),
    Paragraph("Team \u201cThe Traingle\u201d", ParagraphStyle(
        "TeamH", parent=sBody, fontName="Helvetica-Bold", fontSize=13)),
    Paragraph("Bhaumik Bisht  \u00b7  Shivani Bomble  \u00b7  Vinit Jadhav", sBody),
    Paragraph("November 2026", sSmall),
    PageBreak(),
]

# ---------------------------------------------------------------- Page 2: Problem
story += h1("01  \u00b7  The problem", "The barrier is language, not logic.")
story += [
    p("Every year, roughly 8\u201310 lakh first- and second-year computer "
      "science students in Tier-2 and Tier-3 colleges across India study "
      "with Hindi, Marathi and other regional-language backgrounds. They "
      "understand logic. What they cannot do is type their doubt in "
      "English."),
    p("So they stay silent in labs. They copy code from the internet. They "
      "submit assignments they do not understand. And then they fail "
      "practicals, vivas and placement interviews \u2014 even though they "
      "knew the concept."),
    p("This is not a talent problem and it is not an effort problem. A "
      "student who can explain a loop perfectly in Hindi still freezes "
      "when the lab asks for the same loop in English syntax. The doubt "
      "never reaches the teacher, the code never gets written by the "
      "student, and the gap only widens semester after semester."),
    p("Existing tools assume the student can already write the question in "
      "English. Chatbots, forums and video tutorials all start from typed "
      "English. For a student whose first language is not English, that "
      "first step is the whole wall."),
    Paragraph("Code Bol removes that first step. If you can say the problem, "
              "you can start coding.", ParagraphStyle(
                  "Emph", parent=sBody, fontName="Helvetica-Bold",
                  textColor=TEAL)),
    PageBreak(),
]

# ---------------------------------------------------------------- Page 3: Users
story += h1("02  \u00b7  The users", "Built for the students who stay silent.")
story += [
    p("<b>Direct users \u2014 the students.</b> First- and second-year CSE "
      "students in Tier-2/3 colleges, especially in Maharashtra and central "
      "India. They have a smartphone or a shared laptop, Chrome, and a "
      "microphone. They know basic logic from school or their first "
      "semester, but they are slow or stuck when they have to express it "
      "in English code."),
    p("<b>Indirect users \u2014 their teachers.</b> Faculty who today spend "
      "a large part of every lab re-explaining basic syntax and the same "
      "five doubts to fifty students. When students can get a first, "
      "explained answer by voice, teachers get that time back for real "
      "logic, debugging and problem-solving."),
    p("<b>First pilot target: 5,000 students in 20 colleges.</b> The pilot "
      "focuses on Maharashtra and central India, onboarded through coding "
      "clubs and faculty \u2014 the channels students already trust \u2014 "
      "rather than paid advertising."),
    p("The pilot is deliberately narrow: one subject (Python), one flow "
      "(speak, get code, hear the explanation), one region. If it works "
      "there, it can travel; if it does not, we will know exactly where "
      "it broke."),
    PageBreak(),
]

# ---------------------------------------------------------------- Page 4: Solution
story += h1("03  \u00b7  The solution", "Speak the problem. Get the code. "
                                     "Hear every line.")
story += [
    p("<b>Code Bol.</b> Speak the problem in 10 seconds in your own "
      "language \u2014 get working Python code, explained line by line in "
      "that same language."),
    p("One core flow, end to end \u2014 nothing more, and nothing less:"),
    b("<b>1. Speak.</b> Tap the mic and say the problem in Hindi, Marathi "
      "or Hinglish, for example: \u201cEk list me sabse bada number kaise "
      "nikale?\u201d"),
    b("<b>2. Transcript appears.</b> What you said shows on screen, so you "
      "can check it was heard correctly before anything is generated."),
    b("<b>3. Gemini generates the code.</b> The transcript goes to Gemini, "
      "which returns short, working Python code for the problem."),
    b("<b>4. Every line gets a one-line Hinglish explanation.</b> Each line "
      "of code is explained in one short line, in the language you spoke."),
    b("<b>5. Copy the code and learn it.</b> Take the code into your own "
      "editor, run it, change it, and make it yours."),
    p("This is not a full product, and it does not pretend to be one. It "
      "is one flow that works, end to end, for the one moment that matters "
      "most: the moment a student is stuck and cannot ask in English."),
    PageBreak(),
]

# ---------------------------------------------------------------- Page 5: How it works
story += h1("04  \u00b7  How it works", "A simple stack, chosen so the "
                                      "prototype actually runs.")
story += [
    p("<b>Frontend \u2014 React.</b> The React app uses the Web Speech API "
      "in Chrome to capture speech and show the transcript on screen as "
      "the student speaks. The interface shows three things side by side: "
      "the transcript, the generated code with a copy button, and one "
      "short explanation line per code line."),
    p("<b>Backend \u2014 FastAPI.</b> A FastAPI backend receives the "
      "transcript and sends it to Gemini, which returns working Python "
      "code plus a line-by-line Hinglish explanation. Keeping the model "
      "call on the server keeps the frontend light and the key off the "
      "student\u2019s device."),
    p("<b>Example chips.</b> Tappable example problems let anyone try the "
      "flow without speaking \u2014 useful in a noisy classroom, on a "
      "device without a mic, or for a first-time user who wants to see "
      "what it does before trying their own voice."),
    p("<b>Demo mode, zero secrets.</b> A demo mode with canned answers "
      "means the app starts and works with no API key at all. A student, "
      "a teacher or a judge can open it and try the full flow immediately, "
      "with nothing to configure and nothing to install."),
    p("No app install. No account. No setup for the student \u2014 just a "
      "browser, a mic, and a question."),
    PageBreak(),
]

# ---------------------------------------------------------------- Page 6: Dependencies & risks
story += h1("05  \u00b7  What it depends on", "What we need, and what can "
                                             "go wrong.")
story += [
    p("<b>Gemini API</b> \u2014 for code generation, when an API key is "
      "configured. Without a key, the app still runs in demo mode with "
      "canned answers, so the flow can always be shown and tried."),
    p("<b>Web Speech API in Chrome</b> \u2014 for voice input. It needs "
      "internet access and a microphone, and it works best in Chrome on "
      "desktop or Android."),
    p("<b>Internet connectivity</b> \u2014 both speech recognition and the "
      "Gemini call need a connection. The app is a web app, so there is "
      "nothing to download or update."),
    p("<b>A modern browser</b> \u2014 Chrome is the target; any modern "
      "browser with microphone access works for the non-voice parts."),
    p("<b>Risks, stated honestly.</b> Speech recognition quality drops in "
      "noisy rooms and in mixed Hinglish, where a sentence switches "
      "languages mid-way. And Gemini output must be checked \u2014 a model "
      "can produce code that looks right and is not. The UI answers both "
      "risks the same way: it keeps generated code short and runnable, so "
      "a mistake is visible the moment the student runs it, instead of "
      "hiding inside a long program."),
    PageBreak(),
]

# ---------------------------------------------------------------- Page 7: Launch plan
story += h1("06  \u00b7  Launch plan", "Pilot first. Prove it. Then grow.")
story += [
    p("<b>Phase 1 \u2014 Pilot, first 2 months.</b> 20 colleges in "
      "Maharashtra and central India, 5,000 students, onboarded through "
      "coding clubs and faculty. During the pilot we collect voice-quiz "
      "results \u2014 whether students can explain the code they generated "
      "\u2014 so we measure learning, not just clicks."),
    p("<b>Phase 2 \u2014 More languages, more proof.</b> Add more languages "
      "(Marathi, Telugu), add a \u201csolve one yourself by voice\u201d check "
      "after every 10 problems, and add teacher dashboards so faculty can "
      "see which concepts their class is stuck on."),
    p("<b>Phase 3 \u2014 Expand, only if the pilot numbers hold.</b> Expand "
      "to more states and to other first-year subjects (C, Java basics). "
      "Expansion is conditional: if pilot students are not explaining "
      "code better, we fix the product before we grow it."),
    p("The order matters. A wide launch of an unproven tool would only "
      "spread the copy-paste problem faster. The pilot exists to prove "
      "that speaking a problem leads to understanding the answer \u2014 "
      "before a single new college is added."),
    PageBreak(),
]

# ---------------------------------------------------------------- Page 8: Success
story += h1("07  \u00b7  What success looks like",
            "Measured in understanding, not in downloads.")
story += [
    p("Pilot targets for the first 6 months, out of 5,000 pilot students:"),
    b("<b>Regular use:</b> at least 3,000 of the 5,000 pilot students "
      "using Code Bol 3 or more days a week."),
    b("<b>Real understanding:</b> at least 60% able to explain by voice "
      "what each line of their generated code does \u2014 tested by a short "
      "in-app voice quiz after every 10 problems."),
    b("<b>College outcomes:</b> practical pass rates and coding-test "
      "attempts in pilot colleges up by at least 15% versus the previous "
      "semester."),
    p("<b>The hard rule:</b> if students use it but cannot explain the "
      "code, it has failed. Usage without understanding is not success; "
      "it is just a faster way to copy."),
    p("<b>Main risk:</b> students use it only to copy-paste for "
      "assignments. <b>Mitigation:</b> code cannot be copied until the "
      "line-by-line explanation has been heard once, and every 10th "
      "problem must be solved by speaking the logic, with hints only \u2014 "
      "no generated code until the student has tried."),
    PageBreak(),
]

# ---------------------------------------------------------------- Page 9: Team + close
story += h1("08  \u00b7  Team", "Built by students, for students like us.")
story += [
    p("<b>Bhaumik Bisht</b> \u2014 3rd-year Computer Engineering student "
      "(DBATU, Maharashtra). Built VIDHYRA CyberShield, an AI scam "
      "detector in React + FastAPI + Gemini, which is live today, and an "
      "OpenCV Vision Agent in Python + OpenCV with 7/7 tests passing. "
      "Code Bol uses the same stack he has already shipped with."),
    p("<b>Shivani Bomble</b> \u2014 teammate, working on the product and the "
      "pilot with Bhaumik."),
    p("<b>Vinit Jadhav</b> \u2014 teammate, working on the product and the pilot "
      "with Bhaumik."),
    p("We are the users we are building for. We have sat in those labs, "
      "in Tier-2/3 colleges, and watched classmates who knew the logic "
      "go quiet because the question had to be asked in English."),
    Spacer(1, 8 * mm),
    HRFlowable(width="60%", thickness=1.2, color=AMBER, spaceAfter=6 * mm,
               spaceBefore=0, hAlign="CENTER"),
    Paragraph("\u201cThe students already know the logic.<br/>"
              "Code Bol just lets them say it.\u201d", sQuote),
    Spacer(1, 6 * mm),
    Paragraph("Code Bol  \u00b7  "
              "Team \u201cThe Traingle\u201d  \u00b7  November 2026", sCenter),
]

doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    leftMargin=MARGIN, rightMargin=MARGIN,
    topMargin=22 * mm, bottomMargin=18 * mm,
    title="Code Bol — Pitch Deck",
    author="Team The Traingle",
    subject="Voice-first Python learning for Tier-2/3 engineering students",
)
doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
print(f"Wrote {OUT}")
