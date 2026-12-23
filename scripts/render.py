import argparse
import csv
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "assets" / "fonts"
phrases = {}
changes = {}


def copy_for(original):
    if original.isdigit():
        return original
    phrases[original] = original
    return changes.get(original, original)


paper = "#F6F1E6"
ink = "#18181A"
red = "#E44222"
blue = "#264BC0"
navy = "#182854"
gold = "#FFD154"
pink = "#FFA4AA"
green = "#006B56"
mint = "#9FE0B4"
plum = "#431843"
sky = "#97D8FB"


def pt(*a):
    return tuple(round(2 * i) for i in a)


def page(bg=paper):
    global im, d
    im = Image.new("RGB", (3600, 2800), bg)
    d = ImageDraw.Draw(im)


@lru_cache(None)
def font(n, b):
    return ImageFont.truetype(
        str(FONTS / ("Black.ttf" if b else "SemiBold.ttf")), n * 2
    )


def text(x, y, s, n=40, c=ink, b=False, a="mm", width=1700):
    s = copy_for(s)
    while n > 25 and font(n, b).getlength(s) > width * 2:
        n -= 1
    box = d.textbbox(pt(x, y), s, font=font(n, b), anchor=a)
    if min(box) < 0 or box[2] > 3600 or box[3] > 2800 or n < 26:
        raise ValueError("Shorten text: " + s)
    d.text(pt(x, y), s, font=font(n, b), anchor=a, fill=c)


def lines(x, y, s, n=38, c=ink, b=False, a="mm", w=1600):
    for i, t in enumerate(s.split("|")):
        text(x, y + i * round(n * 1.28), t, n, c, b, a, w)


def line(p, c=ink, k=4):
    d.line(pt(*p), fill=c, width=k * 2, joint="curve")


def poly(p, c):
    d.polygon(pt(*p), fill=c)


def rect(x, y, x2, y2, c):
    d.rectangle(pt(x, y, x2, y2), fill=c)


def dot(x, y, r, c):
    d.ellipse(pt(x - r, y - r, x + r, y + r), fill=c)


def arrow(x, y, X, Y, c, k=6, sz=23):
    t = math.atan2(Y - y, X - x)
    line([x, y, X, Y], c, k)
    line(
        [
            X - sz * math.cos(t - 0.65),
            Y - sz * math.sin(t - 0.65),
            X,
            Y,
            X - sz * math.cos(t + 0.65),
            Y - sz * math.sin(t + 0.65),
        ],
        c,
        k,
    )


def header(title, side, accent=red, fg=ink):
    text(76, 132, title, 91, fg, True, "lm", 1190)
    lines(1320, 102, side, 34, accent, True, "lm", 412)
    line([76, 235, 1724, 235], fg, 2)


def finish(layout):
    arr = np.asarray(im.resize((1800, 1400), Image.Resampling.LANCZOS)).astype("int16")
    if layout == "venn":
        arr = arr + np.random.default_rng(5).normal(0, 4.8, (1400, 1800, 1))
    else:
        arr += np.random.default_rng(9).normal(0, 4, (1400, 1800, 1)).astype("int16")
    pic = Image.fromarray(arr.clip(0, 255).astype("uint8"))
    return pic


def icon(x, y, kind, c):
    if kind == "play":
        d.ellipse(pt(x - 36, y - 36, x + 36, y + 36), outline=c, width=9)
        poly([x - 9, y - 17, x + 18, y, x - 9, y + 17], c)
    elif kind == "page":
        line(
            [
                x - 27,
                y - 35,
                x + 27,
                y - 35,
                x + 27,
                y + 35,
                x - 27,
                y + 35,
                x - 27,
                y - 35,
            ],
            c,
            5,
        )
        for j in (-16, 0, 16):
            line([x - 14, y + j, x + 14, y + j], c, 4)
    elif kind == "message":
        line(
            [
                x - 36,
                y - 28,
                x + 36,
                y - 28,
                x + 36,
                y + 20,
                x - 4,
                y + 20,
                x - 21,
                y + 36,
                x - 21,
                y + 20,
                x - 36,
                y + 20,
                x - 36,
                y - 28,
            ],
            c,
            5,
        )
        for j in (-16, 0, 16):
            dot(x + j, y - 3, 3, c)
    elif kind == "check":
        line([x - 32, y, x - 9, y + 21, x + 33, y - 25], c, 8)
    elif kind == "target":
        for r in (14, 33):
            d.ellipse(pt(x - r, y - r, x + r, y + r), outline=c, width=8)
        dot(x, y, 4, c)
    elif kind == "mail":
        d.rectangle(pt(x - 38, y - 27, x + 38, y + 27), outline=c, width=9)
        line([x - 37, y - 25, x, y + 4, x + 37, y - 25], c, 5)


def roadmap():
    page()
    header("FROM INBOX TO VIDEO", "A five-day plan for|one useful clip.")
    for i, (day, verb, copy) in enumerate(
        [
            ("MON", "LISTEN", "Save a question|you hear often."),
            ("TUE", "CHOOSE", "Pick one answer|you can show."),
            ("WED", "WRITE", "Draft a before|and after."),
            ("THU", "FILM", "Read both lines|out loud."),
            ("FRI", "SHARE", "Post the clip.|Invite a reply."),
        ]
    ):
        x = 78 + i * 329
        y = 946 - i * 133
        rect(x, y, x + 329, 1175, [navy, blue, green, red, gold][i])
        fg = ink if i == 4 else paper
        text(x + 24, y + 70, day, 74, fg, True, "lm")
        text(x + 18, y - 160, verb, 43, ink, True, "lm")
        lines(x + 18, y - 96, copy, 32, ink, False, "lm")
        if i > 0:
            arrow(x + 50, 1108, x + 268, 1108, fg, 5, 25)
    icon(240, 1110, "message", paper)
    text(78, 1278, "This week’s question", 38, red, True, "lm")
    text(
        570,
        1278,
        "“How do I follow up without sounding pushy?”",
        44,
        ink,
        False,
        "lm",
        1140,
    )


def cycle():
    page(navy)
    header("THE FEEDBACK LOOP", "Each reply can start|your next video.", gold, paper)
    cx, cy = 900, 813
    for i, col in enumerate([gold, pink, mint, sky]):
        start = 225 + i * 90
        d.arc(
            pt(cx - 406, cy - 406, cx + 406, cy + 406),
            start + 6,
            start + 80,
            fill=col,
            width=113,
        )
        t = math.radians(start + 79)
        x, y = cx + 378 * math.cos(t), cy + 378 * math.sin(t)
        poly(
            [
                x + 60 * math.cos(t),
                y + 60 * math.sin(t),
                x - 60 * math.cos(t),
                y - 60 * math.sin(t),
                x - 71 * math.sin(t),
                y + 71 * math.cos(t),
            ],
            col,
        )
    for x, y, title, copy, col in [
        (900, 313, "ASK", "What feels awkward?", gold),
        (1485, 754, "SHOW", "Film a better|way to say it.", pink),
        (900, 1257, "LISTEN", "Read the replies.", mint),
        (302, 754, "REPEAT", "Turn a follow-up|into a new topic.", sky),
    ]:
        text(x, y, title, 47, col, True)
        lines(x, y + 59, copy, 32, paper)
    icon(900, 686, "message", paper)
    lines(900, 805, "“What if they|still don’t reply?”", 55, paper, True)


def funnel():
    page()
    header("NARROW THE BRIEF", "Work from a broad topic|to one specific scene.", green)
    for j, (w, c, tag, s) in enumerate(
        [
            (1610, navy, "TOPIC", "Client communication"),
            (1280, blue, "MOMENT", "After sending a quote"),
            (950, green, "TENSION", "Silence feels awkward"),
            (620, gold, "VIDEO", "Rewrite one follow-up"),
        ]
    ):
        y = 300 + j * 225
        poly(
            [
                900 - w / 2,
                y,
                900 + w / 2,
                y,
                900 + w / 2 - 139,
                y + 197,
                900 - w / 2 + 139,
                y + 197,
            ],
            c,
        )
        text(900, y + 55, tag, 32, gold if j < 3 else ink, True)
        text(
            900,
            y + 125,
            s,
            55 if j < 3 else 35,
            paper if j < 3 else ink,
            True,
            "mm",
            w - 206,
        )
    text(900, 1265, "“Could I send you a side-by-side comparison?”", 47, green, True)


def matrix():
    page()
    header("WHAT TO ANSWER FIRST", "A sample priority map|for a course provider.", plum)
    for i, (h, q, c) in enumerate(
        [
            ("BUILD AN FAQ", "“Where are the slides?”", pink),
            ("MAKE A VIDEO", "“Can a beginner keep up?”", plum),
            ("REPLY DIRECTLY", "“Can I get a new receipt?”", "#E6DBCC"),
            ("BOOK A CALL", "“Can you train our team?”", gold),
        ]
    ):
        x = 283 + i % 2 * 716
        y = 313 + i // 2 * 443
        rect(x, y, x + 706, y + 433, c)
        fg = paper if i == 1 else ink
        icon(x + 90, y + 95, ["page", "play", "message", "mail"][i], fg)
        text(x + 49, y + 231, h, 55, fg, True, "lm", 625)
        text(x + 49, y + 321, q, 38, fg, False, "lm", 620)
    arrow(234, 1190, 234, 314, ink)
    arrow(284, 1239, 1704, 1239, ink)
    for y, t in [(360, "Often"), (1140, "Rarely")]:
        text(126, y, t, 34, ink, True)
    lines(126, 700, "Asked|how|often?", 33, plum, True)
    text(283, 1304, "Low", 33, ink, True, "lm")
    text(980, 1304, "IMPACT ON ENROLMENT", 36, plum, True)
    text(1703, 1304, "High", 33, ink, True, "rm")


def branching():
    page()
    header("ONE QUESTION, THREE FORMATS", "Match the format to|what people need.")
    text(900, 367, "“How do I follow up on a quote?”", 68, ink, True)
    for i, (title, subtitle, copy, col, kind) in enumerate(
        [
            (
                "VIDEO",
                "Hear the tone",
                "Read the same line twice.|Change only the pace.",
                blue,
                "play",
            ),
            (
                "CAROUSEL",
                "See the steps",
                "Name the quote. Offer help.|Give them time to decide.",
                red,
                "page",
            ),
            (
                "TEMPLATE",
                "Use the words",
                "“Would a comparison help?|I can send one today.”",
                green,
                "message",
            ),
        ]
    ):
        x = 340 + 560 * i
        t = np.linspace(0, 1, 101)
        xs = 900 + (x - 900) * (3 * t * t - 2 * t**3)
        ys = 476 + 367 * t
        for j in range(100):
            line([xs[j], ys[j], xs[j + 1], ys[j + 1]], col, 14)
        dot(x, 850, 96, col)
        icon(x, 850, kind, paper)
        text(x, 1031, title, 55, col, True)
        text(x, 1121, subtitle, 41, ink, True)
        lines(x, 1211, copy, 34, ink, False, "mm", 510)
    dot(900, 476, 22, ink)


def iceberg():
    page("#D4E7EB")
    header("BELOW THE QUESTION", "A possible concern|to check with a client.", blue)
    rect(0, 599, 1800, 1400, navy)
    poly([60, 600, 250, 398, 332, 446, 490, 291, 716, 512, 778, 476, 916, 600], paper)
    poly([60, 600, 332, 446, 490, 291, 405, 600], sky)
    poly([490, 291, 716, 512, 778, 476, 916, 600, 600, 600], "#89BCCC")
    poly([60, 600, 916, 600, 756, 884, 574, 1244, 471, 1320, 345, 1068, 193, 922], blue)
    poly([60, 600, 405, 600, 345, 1068, 193, 922], "#497ADA")
    poly([405, 600, 916, 600, 756, 884, 345, 1068], "#3260CF")
    line([0, 600, 1800, 600], paper, 6)
    for y, x, tag, s in [
        (436, 502, "WHAT THEY ASK", "“It’s been three days.|Should I email again?”"),
        (795, 440, "WHAT THEY MAY FEAR", "“I don’t want to come|across as pushy.”"),
        (
            1121,
            480,
            "WHAT TO CHECK",
            "“Is it the timing or the|wording that worries you?”",
        ),
    ]:
        fg = ink if y < 600 else paper
        line([x, y, 985, y], fg, 3)
        dot(x, y, 11, fg)
        text(1022, y - 54, tag, 38, blue if y < 600 else gold, True, "lm")
        lines(1022, y + 29, s, 46, fg, True, "lm", 705)


def pyramid():
    page()
    header("BUILD FROM THE BASE", "Start at the bottom.|Add one layer at a time.", blue)
    for i, (y, end, c, h, s) in enumerate(
        [
            (305, 627, red, "INVITE", "Ask for the viewer’s next question."),
            (643, 949, blue, "DEMONSTRATE", "Read the original and the rewrite aloud."),
            (965, 1280, navy, "UNDERSTAND", "Find out why following up feels awkward."),
        ]
    ):

        def half(v):
            return (v - 305) * 0.53

        poly(
            [
                600 - half(y),
                y,
                600 + half(y),
                y,
                600 + half(end),
                end,
                600 - half(end),
                end,
            ],
            c,
        )
        cy = [509, 801, 1126][i]
        icon(600, cy, ["message", "play", "target"][i], paper)
        line([600 + half(cy) + 19, cy, 1170, cy], c, 4)
        dot(1170, cy, 8, c)
        text(1202, cy - 45, h, 46, c, True, "lm", 530)
        pair = [
            "Ask for the viewer’s|next question.",
            "Read the original and|the rewrite aloud.",
            "Find out why following|up feels awkward.",
        ][i]
        lines(1202, cy + 31, pair, 35, ink, False, "lm", 520)


def hub_and_spoke():
    page("#FFE6BF")
    header("THE QUOTE TOOLKIT", "Four resources for the|same client question.", plum)
    for x, y in [(343, 510), (1457, 510), (343, 1100), (1457, 1100)]:
        line([900, 798, x, y], plum, 6)
    dot(900, 798, 284, plum)
    icon(900, 682, "message", gold)
    lines(900, 803, "“Which plan|fits my team?”", 52, paper, True)
    for x, y, kind, h, s, c in [
        (343, 510, "page", "PRICE SHEET", "Compare the costs.", green),
        (1457, 510, "play", "WALKTHROUGH", "Show both plans.", blue),
        (343, 1100, "check", "CHECKLIST", "List must-haves.", blue),
        (1457, 1100, "mail", "EMAIL", "Offer a short call.", green),
    ]:
        dot(x, y, 210, c)
        icon(x, y - 83, kind, paper)
        text(x, y + 17, h, 38, paper, True, "mm", 370)
        text(x, y + 82, s, 30, paper, False, "mm", 349)


def before_after():
    page()
    rect(900, 0, 1800, 1400, green)
    for x, fg, tag, title, quote, note in [
        (
            78,
            ink,
            "BEFORE",
            "ASKING FOR|A DECISION",
            "“Have you|decided|yet?”",
            "The client has to give you|an answer.",
        ),
        (
            978,
            paper,
            "AFTER",
            "OFFERING|HELP",
            "“Would a|comparison|help?”",
            "The client can ask for useful|information first.",
        ),
    ]:
        text(x, 106, tag, 39, red if x < 900 else gold, True, "lm")
        line([x, 184, x + 735, 184], fg, 3)
        lines(x, 305, title, 59, fg, True, "lm")
        lines(x, 610, quote, 106, fg, True, "lm", 744)
        line([x, 1080, x + 735, 1080], fg, 3)
        lines(x, 1177, note, 41, fg, False, "lm")
    dot(900, 690, 77, gold)
    arrow(857, 690, 943, 690, ink, 8, 29)


def equation():
    page()
    header("A BETTER FOLLOW-UP", "Three parts you can|reuse in one email.", green)
    for i, (h, s, c, kind) in enumerate(
        [
            ("CONTEXT", "Name the quote.", blue, "page"),
            ("OFFER", "Suggest a next step.", green, "mail"),
            ("SPACE", "Let them take time.", plum, "message"),
        ]
    ):
        x = 317 + i * 583
        dot(x, 530, 199, c)
        icon(x, 474, kind, paper)
        text(x, 599, h, 49, paper, True)
        text(x, 807, s, 38, ink)
        if i < 2:
            line([x + 247, 530, x + 335, 530], ink, 13)
            line([x + 291, 486, x + 291, 574], ink, 13)
    rect(0, 925, 1800, 1400, navy)
    for y in (1123, 1180):
        line([97, y, 220, y], gold, 18)
    lines(
        312,
        1048,
        "“About the quote I sent on Monday,|would a side-by-side comparison help?|Take your time deciding.”",
        56,
        paper,
        True,
        "lm",
        1400,
    )


def bridge():
    page("#FCE9D6")
    header("BRIDGE THE GAP", "What helps a buyer|make a choice?", blue)
    rect(0, 972, 1800, 1400, navy)
    rect(0, 663, 365, 1080, green)
    rect(1435, 663, 1800, 1080, green)
    d.arc(pt(285, 651, 1515, 1521), 180, 360, fill=red, width=114)
    line([300, 672, 1500, 672], ink, 11)
    for x in range(400, 1410, 66):
        y = 1086 - 435 * math.sqrt(1 - ((x - 900) / 615) ** 2)
        if y > 672:
            line([x, 676, x, y], red, 6)
    for x, h, s in [
        (212, "TODAY", "Two quotes.|No clear winner."),
        (900, "THE BRIDGE", "Compare one real task|under both plans."),
        (1588, "GOAL", "A choice the team|can explain."),
    ]:
        text(x, 374, h, 43, blue if x == 900 else ink, True)
        lines(x, 461, s, 37, ink, False, "mm", 402 if x != 900 else 600)
    arrow(433, 617, 1367, 617, blue, 6, 26)
    text(900, 1090, "THE MISSING DETAIL", 35, gold, True)
    lines(
        900,
        1183,
        "“Can every team member approve a draft,|or does that require the higher plan?”",
        48,
        paper,
        True,
    )


def switchback():
    clay = "#A85A52"
    ivory = "#F6EEE2"
    honey = "#F3CD6E"
    page(clay)
    text(900, 90, "THE FIVE-DAY VIDEO BLUEPRINT", 56, "white", True, "mm", 1590)
    stages = [
        (
            "Spot it",
            "MONDAY",
            "Read the questions in|your inbox.",
            "Save one that keeps|coming up.",
        ),
        (
            "Choose it",
            "TUESDAY",
            "Pick a situation you|can demonstrate.",
            "Example: a quote that|got no reply.",
        ),
        (
            "Rewrite it",
            "WEDNESDAY",
            "Start with “Have you|decided yet?”",
            "Try “Would a comparison|help you choose?”",
        ),
        (
            "Film it",
            "THURSDAY",
            "Read both versions|out loud.",
            "Pause so viewers can|hear the difference.",
        ),
        (
            "Share it",
            "FRIDAY",
            "Post the clip with|both lines on screen.",
            "Ask viewers what they|would say instead.",
        ),
    ]
    for number, ((x, y), (name, period, first, second)) in enumerate(
        zip([(80, 215), (640, 215), (1200, 215), (1200, 795), (640, 795)], stages), 1
    ):
        d.rounded_rectangle(
            pt(x, y, x + 520, y + 431), radius=88, outline=ivory, width=14
        )
        dot(x + 260, y, 43, ivory)
        dot(x + 260, y, 36, clay)
        text(x + 260, y - 1, str(number), 45, "white", True)
        heading = copy_for(name).upper()
        size = 50
        while size > 30 and font(size, True).getlength(heading) > 920:
            size -= 1
        if not heading or font(size, True).getlength(heading) > 920:
            raise ValueError("Shorten the step title: " + heading)
        face = font(size, True)
        left = x + 260 - face.getlength(heading) / 4
        d.text(pt(left, y + 93), heading[0], font=face, fill=honey, anchor="lm")
        d.text(
            pt(left + face.getlength(heading[0]) / 2, y + 93),
            heading[1:],
            font=face,
            fill="white",
            anchor="lm",
        )
        text(x + 260, y + 150, period, 31, honey, True, "mm", 440)
        line([x + 70, y + 182, x + 450, y + 182], ivory, 3)
        for offset, body in [(225, first), (326, second)]:
            dot(x + 53, y + offset, 5, honey)
            lines(x + 80, y + offset, body, 29, "white", False, "lm", 408)
    for start, end, y in [(603, 634, 430), (1163, 1194, 430), (1197, 1166, 1010)]:
        arrow(start, y, end, y, ivory, 7, 28)
    line([1460, 652, 1460, 754], ivory, 7)
    text(340, 942, "ONE QUESTION", 49, honey, True, "mm", 513)
    lines(340, 1017, "FIVE DAYS TO MAKE|ONE USEFUL VIDEO.", 33, ivory, True, "mm", 505)


def orbit():
    slate = "#2E3A47"
    cyan = "#40C4DC"
    wheat = "#F0D682"
    page(slate)
    text(900, 90, "THE CLIENT FEEDBACK BLUEPRINT", 56, "white", True, "mm", 1590)
    d.ellipse(pt(330, 282, 1470, 1190), outline=cyan, width=32)
    stages = [
        ("target", "PICK A TOPIC", "Choose a question|clients often ask."),
        ("message", "LISTEN", "Capture the words|they actually use."),
        ("page", "DRAFT", "Write one specific|example."),
        ("play", "RECORD", "Show how the new|wording sounds."),
        ("mail", "PUBLISH", "Invite viewers to|share a question."),
        ("check", "REVIEW", "Use their replies to|pick the next topic."),
    ]
    positions = [
        (640, 175),
        (1180, 405),
        (1180, 835),
        (640, 1065),
        (100, 835),
        (100, 405),
    ]
    for number, ((x, y), (kind, heading, body)) in enumerate(zip(positions, stages), 1):
        d.rounded_rectangle(
            pt(x, y, x + 520, y + 206), radius=68, outline=cyan, fill=slate, width=14
        )
        line([x + 128, y + 34, x + 128, y + 172], wheat, 5)
        icon(x + 64, y + 103, kind, "white")
        text(x + 152, y + 52, str(number), 38, wheat, True, "lm")
        text(x + 190, y + 52, heading, 33, "white", True, "lm", 305)
        lines(x + 152, y + 111, body, 28, "#E1EBF2", False, "lm", 346)


def venn(colors):
    global im
    size = (3600, 2800)
    paper, ink, left, right, overlap, orange, highlight = colors
    img = Image.new("RGB", size, paper)

    def label(x, y, s, sz, col=ink, weight=0, align="lt", face="SemiBold.ttf"):
        s = copy_for(s)
        f = ImageFont.truetype(str(FONTS / face), sz * 2)
        limit = {
            69: 772,
            854: 518,
            1410: 336,
            401: 438,
            1400: 443,
            900: 436,
            74: 616,
            718: 1012,
        }.get(x, 500)
        while sz > 26 and f.getlength(s) > 2 * limit:
            sz -= 1
            f = ImageFont.truetype(str(FONTS / face), sz * 2)
        if f.getlength(s) > 2 * limit:
            raise ValueError("Shorten text: " + s)
        draw = ImageDraw.Draw(img)
        draw.text(
            (2 * x, 2 * y), s, font=f, anchor=align, fill=col, stroke_width=weight
        )

    def rule(y):
        ImageDraw.Draw(img).line((152, 2 * y, 3448, 2 * y), ink, 4)

    def oval(cx, cy, rx, ry, angle, phase):
        t = np.linspace(0, 2 * np.pi, 900)
        r = 1 + 0.028 * np.cos(3 * t + phase) + 0.012 * np.sin(4 * t - 1)
        x = rx * r * np.cos(t)
        y = ry * r * np.sin(t)
        a = np.deg2rad(angle)
        points = np.stack(
            [cx + x * np.cos(a) - y * np.sin(a), cy + x * np.sin(a) + y * np.cos(a)],
            axis=1,
        )
        mask = Image.new("L", size)
        ImageDraw.Draw(mask).polygon([tuple(p) for p in 2 * points], fill=255)
        return mask

    a = oval(615, 715, 546, 355, 14, 0.8)
    b = oval(1193, 718, 549, 366, -19, 2.6)
    img.paste(left, mask=a)
    img.paste(right, mask=b)
    img.paste(overlap, mask=ImageChops.multiply(a, b))

    black = "Black.ttf"

    label(69, 96, "WHAT’S WORTH", 92, ink, 0, "lt", black)
    label(835, 96, "FILMING?", 92, orange, 0, "lt", black)
    label(1410, 90, "Find a question", 34)
    label(1410, 135, "your clients ask.", 34)
    label(1410, 180, "Show the answer.", 34)
    rule(282)
    draw = ImageDraw.Draw(img)

    def path(x, y, pts):
        draw.line(
            [(2 * (x + i), 2 * (y + j)) for i, j in pts],
            fill=paper,
            width=11,
            joint="curve",
        )

    def circle(x, y, r, solid=False):
        draw.ellipse(
            ((x - r) * 2, (y - r) * 2, (x + r) * 2, (y + r) * 2),
            outline=paper,
            width=10,
            fill=paper if solid else None,
        )

    def iconbox(x, y, w, h):
        draw.rounded_rectangle(
            ((x - w) * 2, (y - h) * 2, (x + w) * 2, (y + h) * 2),
            radius=17,
            outline=paper,
            width=11,
        )

    iconbox(401, 534, 44, 30)
    draw.rectangle((750, 1118, 791, 1134), fill=left)
    path(401, 534, [(-24, 26), (-24, 46), (-5, 29), (0, 29)])
    for dx in [-17, 0, 17]:
        circle(401 + dx, 534, 4, True)
    circle(900, 606, 38)
    draw.polygon([(1782, 1174), (1782, 1250), (1844, 1212)], fill=paper)
    path(1400, 538, [(-35, 32), (27, -30), (39, -18), (-23, 44), (-39, 48), (-35, 32)])
    path(1400, 538, [(15, -18), (27, -6)])
    path(1400, 538, [(-15, 46), (43, 46)])

    def centered(x, y, s, size, color=paper, face="SemiBold.ttf"):
        label(x, y, s, size, color, 0, "mm", face)

    for x, heading, lines in [
        (
            401,
            "Clients ask",
            ["“I sent a quote and", "heard nothing back.", "Should I follow up?”"],
        ),
        (
            1400,
            "You show",
            ["Replace a request", "for a decision with", "an offer to help."],
        ),
    ]:
        centered(x, 655, heading.upper(), 50, paper, black)
        for i, s in enumerate(lines):
            centered(x, 744 + i * 51, s, 37)
    centered(900, 696, "VIDEO IDEA", 31, highlight, black)
    for i, s in enumerate(["How to follow up", "without sounding", "pushy"]):
        centered(900, 778 + i * 57, s, 43, paper, black)
    rule(1153)
    label(77, 1209, "BEFORE", 30, ink, 0, "lt", black)
    label(74, 1270, "“Have you decided yet?”", 41)
    label(720, 1209, "AFTER", 30, orange, 0, "lt", black)
    label(718, 1270, "“Would it help if I compared the two options?”", 41)

    im = img


LAYOUTS = {
    "roadmap": roadmap,
    "cycle": cycle,
    "funnel": funnel,
    "matrix": matrix,
    "branching": branching,
    "iceberg": iceberg,
    "pyramid": pyramid,
    "venn": venn,
    "hub-and-spoke": hub_and_spoke,
    "before-after": before_after,
    "equation": equation,
    "bridge": bridge,
    "switchback": switchback,
    "orbit": orbit,
}


def main():
    global changes
    with (ROOT / "references" / "palettes.csv").open(encoding="utf-8") as table:
        rows = csv.reader(table)
        next(rows)
        palettes = {row[0]: row[1:8] for row in rows}
    parser = argparse.ArgumentParser(
        description="Render an editorial graphic or extract its copy as JSON."
    )
    parser.add_argument("layout", choices=LAYOUTS)
    parser.add_argument(
        "output", type=Path, help="New .png graphic or .json copy template"
    )
    parser.add_argument(
        "--copy", type=Path, help="JSON mapping original text lines to replacements"
    )
    parser.add_argument("--palette", choices=palettes, help="Venn diagram colourway")
    args = parser.parse_args()
    if args.output.suffix not in (".png", ".json"):
        parser.error("Use .png or .json")
    if args.palette and args.layout != "venn":
        parser.error(
            "Palette presets apply to venn. See references/design.md for custom colours."
        )
    if args.copy:
        if args.output.suffix != ".png":
            parser.error("Use --copy with a .png output")
        changes = json.loads(args.copy.read_text(encoding="utf-8"))
        if not isinstance(changes, dict) or not all(
            isinstance(v, str) and v.strip() and v.isprintable()
            for v in changes.values()
        ):
            parser.error("Give each key one non-empty line of text.")
    if args.layout == "venn":
        venn(palettes[args.palette or "Studio Original"])
    else:
        LAYOUTS[args.layout]()
    unknown = changes.keys() - phrases.keys()
    if unknown:
        parser.error("Unknown text keys: " + repr(sorted(unknown)))
    if args.output.suffix == ".json":
        with args.output.open("x", encoding="utf-8") as dest:
            json.dump(phrases, dest, ensure_ascii=False, indent=2)
    else:
        pic = finish(args.layout)
        with args.output.open("xb") as dest:
            pic.save(dest, format="PNG", compress_level=3)


if __name__ == "__main__":
    main()
