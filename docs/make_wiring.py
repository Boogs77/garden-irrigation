"""Draws the assembly diagram: writes wiring.svg next to this file."""

from pathlib import Path

W, H = 1123, 794  # A4 landscape at 96 dpi
BLUE = "#1414d8"
out = []


def rect(x, y, w, h, fill="none", stroke="none", sw=1, rx=0, extra=""):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
               f'stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def circle(x, y, r, fill, stroke="none", sw=1):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def line(x1, y1, x2, y2, color, sw=1, extra=""):
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" {extra}/>')


def text(x, y, s, size=12, color="#000", anchor="start", bold=True, extra=""):
    weight = "bold" if bold else "normal"
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
               f'font-weight="{weight}" {extra}>{s}</text>')


def label(x, y, s, size=12, anchor="start"):
    text(x, y, s, size, "#000", anchor)


def wire(points, color, sw=4):
    d = " ".join(f"{x},{y}" for x, y in points)
    out.append(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"/>')
    for x, y in (points[0], points[-1]):
        circle(x, y, 5, color)


def frame():
    rect(0, 0, W, H, "#fff")
    rect(14, 14, W - 28, H - 28, stroke="#8b1a1a")
    rect(28, 28, W - 56, H - 56, stroke="#8b1a1a")
    step = (W - 56) / 5
    for i in range(5):
        for y in (25, H - 17):
            text(28 + step * i + step / 2, y, i + 1, 9, "#8b1a1a", "middle", False)
        for y1, y2 in ((14, 28), (H - 28, H - 14)):
            line(28 + step * (i + 1), y1, 28 + step * (i + 1), y2, "#8b1a1a")
    step = (H - 56) / 4
    for i, letter in enumerate("ABCD"):
        for x in (21, W - 21):
            text(x, 28 + step * i + step / 2, letter, 9, "#8b1a1a", "middle", False)
        if i < 3:
            for x1, x2 in ((14, 28), (W - 28, W - 14)):
                line(x1, 28 + step * (i + 1), x2, 28 + step * (i + 1), "#8b1a1a")


def title():
    text(W / 2, 112, "GARDEN IRRIGATION", 52, anchor="middle")


ROW = [255 + i * 23 for i in range(15)]
LEFT = ["A0", "G", "VU", "S3", "S2", "S1", "SC", "S0", "SK", "GND", "3V3", "EN", "RST", "GND", "VIN"]
RIGHT = ["D0", "D1", "D2", "D3", "D4", "3V3", "GND", "D5", "D6", "D7", "D8", "RX", "TX", "GND", "3V3"]


def nodemcu():
    rect(440, 195, 220, 448, "#1c1c22", "#000", 2, 6)
    # ESP-12E module with its antenna
    rect(500, 202, 100, 130, "#14213d", "#444")
    out.append('<path d="M510 226 V210 H524 V226 H538 V210 H552 V226 H566 V210 H580 V226 H590" '
               'fill="none" stroke="#c9a227" stroke-width="3"/>')
    rect(512, 236, 76, 88, "#c3c7cc", "#777", 1, 3)
    text(550, 278, "ESP-12E", 12, anchor="middle")
    text(550, 294, "ESP8266", 10, anchor="middle", bold=False)
    # USB connector and buttons
    rect(525, 612, 50, 34, "#c9ccd1", "#666", 1, 3)
    for x, name in ((458, "RST"), (618, "FLASH")):
        rect(x, 596, 24, 24, "#ddd", "#555", 1, 2)
        circle(x + 12, 608, 7, "#222")
        text(x + 12, 632, name, 7, "#fff", "middle")
    for y, left, right in zip(ROW, LEFT, RIGHT):
        circle(455, y, 6, "#d4af37")
        circle(645, y, 6, "#d4af37")
        text(466, y + 4, left, 10, "#fff")
        text(634, y + 4, right, 10, "#fff", "end")
    text(550, 180, "NodeMCU V3 LoLin (ESP8266)", 13, anchor="middle")


RC = {"SDA": 250, "SCK": 276, "MOSI": 302, "MISO": 328, "IRQ": 354, "GND": 380, "RST": 406, "3.3V": 432}


CH = [215 + i * 70 for i in range(6)]


def relays():
    rect(740, 180, 128, 468, "#1747a6", "#0b2c6b", 2, 6)
    text(804, 168, "6-relay board, active high", 12, anchor="middle")
    for i, y in enumerate(CH):
        circle(752, y, 6, "#d4af37")
        text(762, y + 4, f"IN{i + 1}", 9, "#fff")
        rect(786, y - 24, 46, 50, "#3b82f6", "#0b2c6b", 2, 3)
        text(809, y + 5, f"K{i + 1}", 12, "#fff", "middle")
        rect(842, y - 24, 22, 50, "#2f9e44", "#14532d", 1, 2)
        for dy, name in ((-10, "NO"), (14, "C")):
            circle(855, y + dy, 6, "#c9ccd1", "#555")
            text(840, y + dy + 3, name, 7, "#fff", "end")
    for name, y in (("VCC", 610), ("GND", 632)):
        circle(752, y, 6, "#d4af37")
        text(762, y + 4, name, 9, "#fff")


def valves():
    for i, y in enumerate(CH):
        yy = y - 10
        rect(942, yy - 16, 58, 32, "#3a3f47", "#111", 1, 5)
        rect(952, yy + 16, 38, 16, "#2f7d4a", "#14532d", 1, 3)
        rect(936, yy + 20, 16, 8, "#b8bcc4")
        rect(990, yy + 20, 16, 8, "#b8bcc4")
        text(971, yy + 4, "SPARE" if i == 5 else f"VALVE {i + 1}", 9, "#fff", "middle")


def supply12():
    rect(752, 660, 118, 40, "#c9ccd1", "#555", 2, 4)
    text(806, 677, "12 V 5 A supply", 10, anchor="middle")
    text(806, 691, "for the valves", 9, anchor="middle", bold=False)
    text(862, 671, "+", 11, anchor="end")
    text(862, 695, "&#8722;", 11, anchor="end")


def table():
    label(62, 214, "CONNECTIONS", 13)
    rows = [("NodeMCU", "Goes to"), ("D1", "relay IN1"), ("D2", "relay IN2"), ("D5", "relay IN3"), ("D6", "relay IN4"),
            ("D7", "relay IN5"), ("D8", "relay IN6 (spare)"), ("VIN", "+5V, relay VCC"), ("GND", "relay GND, supply GND")]
    for i, (a, b) in enumerate(rows):
        y = 224 + i * 21
        rect(62, y, 70, 21, "#eee" if i == 0 else "#fff", "#555")
        rect(132, y, 170, 21, "#eee" if i == 0 else "#fff", "#555")
        text(97, y + 15, a, 11, anchor="middle")
        text(140, y + 15, b, 11, bold=i == 0)


def wiring():
    colors = ["#d9b800", "#00b31a", "#1565ff", "#ff8c00", "#8e44ad", "#00a5b5"]
    for i, (pin, channel) in enumerate(zip((1, 2, 7, 8, 9, 10), (680, 695, 710, 722, 692, 674))):
        wire([(645, ROW[pin]), (channel, ROW[pin]), (channel, CH[i]), (752, CH[i])], colors[i], 3)
    # relay board supply
    wire([(645, ROW[13]), (660, ROW[13]), (660, 632), (752, 632)], "#000")
    wire([(420, ROW[14]), (420, 672), (728, 672), (728, 610), (752, 610)], "#e00000")
    circle(420, ROW[14], 5, "#e00000")
    # 5 V supply
    wire([(338, 568), (380, 568), (380, ROW[14]), (455, ROW[14])], "#e00000")
    wire([(338, 542), (400, 542), (400, ROW[13]), (455, ROW[13])], "#000")
    text(400, ROW[14] + 18, "+5V", 12, anchor="end")
    text(410, ROW[13] - 8, "GND", 12)
    # 12 V valve circuit
    for y in CH:
        wire([(855, y - 10), (942, y - 10)], "#c2410c", 3)
        wire([(855, y + 14), (892, y + 14)], "#e00000", 3)
        wire([(1000, y - 10), (1055, y - 10)], "#000", 3)
    wire([(870, 668), (892, 668), (892, CH[0] + 14)], "#e00000")
    wire([(870, 692), (1055, 692), (1055, CH[0] - 10)], "#000")
    for y in CH:
        circle(892, y + 14, 5, "#e00000")
        circle(1055, y - 10, 5, "#000")
    text(886, 182, "+12V", 11, anchor="middle")
    text(1055, 182, "12V &#8722;", 11, anchor="middle")


def note():
    text(330, 722, "Suggested: a 1N4007 diode across each valve.", 11)
    text(330, 739, "All six zones can be open together (valves up to 0.6 A each).", 11)


def power():
    # AC-DC module
    rect(215, 505, 135, 110, "#1f7a3d", "#0e4a22", 2, 4)
    rect(262, 522, 52, 58, "#e0b21f", "#8a6d0b", 2, 3)
    rect(236, 588, 46, 18, "#2456c8", "#12306e", 1, 2)
    circle(327, 596, 13, "#222", "#999", 2)
    circle(326, 522, 10, "#222", "#999", 2)
    for y, name in ((530, "AC"), (590, "AC")):
        circle(227, y, 6, "#d4af37")
        text(237, y + 4, name, 10, "#fff")
    for y, name in ((542, "GND"), (568, "+5V")):
        circle(338, y, 6, "#d4af37")
        text(330, y + 4, name, 10, "#fff", "end")
    label(282, 490, "ISOLATED 5 V 2 A SUPPLY", 11, "middle")
    # mains terminal
    rect(62, 510, 44, 100, "#2f9e44", "#14532d", 2, 3)
    for y, name in ((530, "L"), (590, "N")):
        circle(84, y, 10, "#c9ccd1", "#555", 2)
        line(78, y - 5, 90, y + 5, "#555", 2)
        text(52, y + 5, name, 16, anchor="middle")
    label(108, 490, "MAINS 230 V AC", 12, "middle")
    wire([(84, 590), (227, 590)], "#1f4fd1", 5)
    wire([(84, 530), (227, 530)], "#7a4419", 5)
    # suggested fuse, not fitted on the original
    rect(128, 518, 62, 24, "#fff", "#d00000", 2, 4, 'stroke-dasharray="5 3"')
    line(135, 530, 183, 530, "#7a4419", 2)
    label(159, 628, "Suggested fuse T500mA", 10, "middle")
    text(159, 642, "not fitted on the original", 9, "#d00000", "middle")
    # warning
    rect(52, 678, 250, 62, "#fff4cc", "#d00000", 2, 6)
    out.append('<path d="M82 688 L104 728 H60 Z" fill="#ffd400" stroke="#000" stroke-width="2"/>')
    text(82, 723, "!", 24, anchor="middle")
    text(114, 708, "DANGER: 230 V", 13, "#d00000")
    text(114, 726, "Unplug before touching", 10)


def title_block():
    x, y = 780, 708
    rect(x, y, 315, 58, stroke="#8b1a1a")
    line(x, y + 24, x + 315, y + 24, "#8b1a1a")
    line(x, y + 41, x + 315, y + 41, "#8b1a1a")
    line(x + 250, y, x + 250, y + 58, "#8b1a1a")
    text(x + 8, y + 16, "TITLE:", 9, "#8b1a1a", bold=False)
    text(x + 145, y + 17, "GARDEN IRRIGATION", 13, anchor="middle")
    text(x + 258, y + 16, "REV: 1.1", 10, BLUE, bold=False)
    text(x + 8, y + 36, "Project: github.com/Boogs77", 10, bold=False)
    text(x + 258, y + 36, "Sheet: 1/1", 10, bold=False)
    text(x + 8, y + 53, "Date: 2026-12-13", 10, bold=False)
    text(x + 120, y + 53, "Drawn by: Boogs77", 10, bold=False)


frame()
title()
table()
nodemcu()
relays()
valves()
supply12()
power()
wiring()
note()
title_block()

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="Verdana, DejaVu Sans, sans-serif">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_name("wiring.svg").write_text(svg, encoding="utf-8")
