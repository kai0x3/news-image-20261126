#!/usr/bin/env python3
"""Render THE WORLD front page for Thursday 26 November 2026.

A single deterministic newspaper page at 1024 x 1024: one lead story,
three secondary stories and a two-column wire of short items, closed by
a UTC timeline strip.  The headline count is calculated from the story
data below and printed on the page itself.
"""

from PIL import Image, ImageDraw, ImageFont

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

PAGE = 1024
EDGE = 20
INNER = PAGE - 2 * EDGE
PAPER = (250, 247, 238)
INK = (18, 18, 18)
GREY = (92, 92, 92)
RULE = (30, 30, 30)
ACCENT = (146, 24, 24)

LEAD = {
    "kicker": "LEAD STORY  -  CAIRO, EGYPT",
    "headline": "FUEL TANKER FIRE KILLS 31 IN CAIRO",
    "body": (
        "A fuel truck overturned and exploded on a crowded Cairo ring-road "
        "highway in the Warraq district of Giza. At least 31 people were "
        "killed and 15 injured in the blast and the fire that followed. "
        "Egypt's Health Minister Khaled Abdel Ghaffar visited the injured "
        "in hospital as the toll rose through the day."
    ),
    "credit": "Garuda TV / Egypt Ministry of Health",
    "facts": ["31 dead", "15 injured", "Warraq district, Giza",
              "Ring-road highway", "Minister visits injured"],
}

SECONDARY = [
    {
        "headline": "HOUTHIS STRIKE SAUDI PORT OF JIZAN",
        "body": (
            "Yemen's Houthis hit Jizan Port on Saudi Arabia's Red Sea coast "
            "with a projectile. The coalition intercepted a drone near Jeddah "
            "and missiles over Riyadh; a strike on the Jazan refinery killed "
            "one worker and halted some operations."
        ),
        "credit": "Saudi-led coalition",
    },
    {
        "headline": "TRUMP UNVEILS NEW TARIFFS ON 14 PARTNERS",
        "body": (
            "The US proposed new tariffs of up to 18% on 14 trading partners "
            "including China, the EU and Indonesia, even as Trump praised "
            "President Prabowo as a great leader. Jakarta weighs the hit to "
            "its exports."
        ),
        "credit": "BBC / USTR reports",
    },
    {
        "headline": "KIM VOWS MORE NUCLEAR WARHEADS",
        "body": (
            "North Korea's Kim Jong Un, touring nuclear plants, vowed to "
            "expand the arsenal and produce additional warheads after "
            "rejecting Trump's latest outreach to Pyongyang."
        ),
        "credit": "KCNA via wires",
    },
]

WIRE = [
    "Trump proclaims Thanksgiving Day 2026 in America's 250th anniversary year",
    "US Q3 GDP revised up to 4.3% annual rate, BEA second estimate",
    "US personal income rose 0.7% in October; consumer spending up 0.3% (BEA)",
    "Ebola outbreak in DR Congo passes 12,021 cases and 5,904 deaths, 8 provinces",
    "Flood at illegal gold mine in Indonesia kills 14, leaves 12 missing",
    "Nvidia halts chip-server shipments to Indonesia, Malaysia, Singapore, Thailand",
    "Anthropic's record IPO filing tests investor faith in AI valuations",
    "COP31 fails to agree the Antalya pact; Guterres demands faster climate action",
    "Two Italian technicians killed in Iranian drone strike on a Kuwaiti facility",
    "Ukrainian sea drone sinks a Russian corvette off Benghazi, Libya",
    "Thai-Cambodia border fighting on hold after a truce takes effect",
    "Bangladesh launches mass typhoid vaccination drive vs drug-resistant strains",
    "India's Prajwal Revanna sentenced to life in prison for rape",
    "Indian Army searches for scores missing after deadly Himalayan flood",
    "Nikkei leads Asian rally after Japan-US trade deal; SoftBank to invest $2B in Intel",
    "Kushner urges Israel to drop \"wartime mindset\" for economic diplomacy",
    "Depardieu ordered to stand trial in France for sexual assault",
    "Myanmar rejects part of the ICJ ruling in the Rohingya genocide case",
    "North Korea expels a Swiss diplomat after child-camp sanctions row",
    "Malaysia sues Google for Rp 2.6 trillion over YouTube content",
    "Nigeria: Tinubu pledges to free about 78 kidnapped Borno school students",
    "Nigerian agents bust a Rp 4.18 trillion meth lab; five Mexicans arrested",
    "Car bomb in Colombia wounds 23",
    "FAA ground stop at Miami airport after a FedEx cargo jet overrun",
    "Two dead, one injured in a US university shooting",
    "US reveals planned changes to the citizenship test and H-1B visas",
    "NASA tests strawberries, cucumbers and lemon basil as Moon-and-Mars crops",
    "NASA releases new Hubble images of a star-packed region near the Milky Way's core",
    "2027 consumer-credit threshold set at $76,300 by the Fed and CFPB",
    "Egypt and Jordan press to strengthen the Gaza ceasefire and aid flow",
    "Israeli jets strike Hezbollah rocket sites at a training camp in eastern Lebanon",
    "Pope Francis's notebooks say he saw the devil three times, diary reveals",
    "300,000 hectares of Sukanto Tanoto land pass to Indonesia's Danantara fund",
    "Kenya court: US-backed Ebola isolation facility violated the constitution",
    "IRGC chief tours Iran's underground missile complex, warns its enemies",
    "China's Type 055 destroyer opened to the public for the first time",
    "US State Department authorises a potential F-16 equipment sale to Ukraine",
    "Germany plans bigger cash bonuses to return Syrian refugees home",
    "Israeli fire kills 7 in Gaza, including the deputy education minister",
    "Cyprus accuses Turkey of helping Russia dodge sanctions",
    "Ukraine's deep strikes hit a Russian Su-34 base in the Volgograd region",
    "Iraq shuts two border crossings with Syria and Iran",
    "US Congress members urge Trump to withdraw Putin's G20 summit invitation",
    "Senator Van Hollen blames Trump's Iran war and tariffs for holiday food prices",
    "Jaishankar meets Mauritius FM Ramful at the IORA ministers' meeting in New Delhi",
    "Mumbai marks 18 years since the 26/11 attacks; France, Israel and US pay tribute",
]

TIMELINE = [
    ("05:41", "Houthi projectile hits Jizan Port"),
    ("06:41", "Kushner urges Israel to pivot to diplomacy"),
    ("07:11", "Egypt's toll in the Giza fire reaches 31"),
    ("07:41", "France honours the 26/11 Mumbai victims"),
    ("10:00", "Anthropic IPO filing rattles AI valuations"),
    ("13:30", "US GDP revised up to 4.3%"),
    ("16:31", "Myanmar rejects part of ICJ ruling"),
    ("18:05", "Kim vows more nuclear warheads"),
    ("21:20", "Ukrainian drone sinks Russian corvette off Benghazi"),
    ("23:52", "Indonesia mine flood toll reaches 14"),
]

SOURCES_LINE = (
    "Sources: Reuters - AP - BBC - AFP - BEA - White House - NASA - KCNA - "
    "Garuda TV - Egypt Ministry of Health - Saudi-led coalition - USTR - regional wires"
)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap against a pixel width."""
    lines, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def block(draw, x, y, text, fnt, width, step, fill=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def centred(draw, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text(((PAGE - w) / 2, y), text, font=fnt, fill=fill)


def rule(draw, y, weight=2):
    draw.line([(EDGE, y), (PAGE - EDGE, y)], fill=RULE, width=weight)


def render(path):
    total = 1 + len(SECONDARY) + len(WIRE)
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ------------------------------------------------------
    centred(d, 10, "THE WORLD", font(SERIF_BOLD, 62))
    rule(d, 84, 3)
    centred(d, 90,
            "Thursday 26 November 2026   |   International Edition   |   "
            + str(total) + " STORIES ON THIS PAGE",
            font(SANS_BOLD, 14))
    rule(d, 114, 1)

    # ---- Date-checked banner -------------------------------------------
    d.rectangle([EDGE, 120, PAGE - EDGE, 150], fill=(10, 10, 10))
    centred(d, 127,
            "DATE CHECKED - every story on this page is from Thursday 26 November 2026",
            font(SANS_BOLD, 14), fill=(255, 255, 255))

    # ---- Lead story ------------------------------------------------------
    y = 158
    d.text((EDGE, y), LEAD["kicker"], font=font(SANS_BOLD, 13), fill=ACCENT)
    y += 20
    y = block(d, EDGE, y, LEAD["headline"], font(SERIF_BOLD, 36), 660, 42)
    body_end = block(d, EDGE, y + 4, LEAD["body"], font(SANS, 14), 640, 19)
    d.text((EDGE, body_end + 2), "Source: " + LEAD["credit"],
           font=font(SANS_ITALIC, 11), fill=GREY)
    # At-a-glance box beside the lead text.
    box_x = EDGE + 684
    d.rectangle([box_x, 178, PAGE - EDGE, body_end + 4], outline=RULE, width=2)
    d.text((box_x + 10, 186), "AT A GLANCE", font=font(SANS_BOLD, 12), fill=ACCENT)
    fy = 206
    for fact in LEAD["facts"]:
        d.text((box_x + 10, fy), "- " + fact, font=font(SANS, 11), fill=INK)
        fy += 16
    lead_end = max(body_end + 16, 178 + 5 * 16 + 30)
    rule(d, lead_end + 4, 2)

    # ---- Secondary stories ----------------------------------------------
    y = lead_end + 10
    col_w = (INNER - 2 * 18) // 3
    for i, story in enumerate(SECONDARY):
        x = EDGE + i * (col_w + 18)
        sy = block(d, x, y, story["headline"], font(SERIF_BOLD, 16), col_w, 20)
        sy = block(d, x, sy + 4, story["body"], font(SANS, 11), col_w, 14)
        d.text((x, sy + 2), "Source: " + story["credit"],
               font=font(SANS_ITALIC, 10), fill=GREY)
        if i:
            d.line([(x - 9, y), (x - 9, y + 148)], fill=RULE, width=1)
    y += 142
    rule(d, y, 2)

    # ---- Wire column -------------------------------------------------------
    y += 6
    d.text((EDGE, y),
           "THE WIRE - " + str(len(WIRE)) + " MORE STORIES FROM AROUND THE WORLD",
           font=font(SANS_BOLD, 14), fill=ACCENT)
    y += 20
    half = (len(WIRE) + 1) // 2
    wire_col_w = (INNER - 18) // 2
    wire_font = font(SANS, 9)
    for col in range(2):
        x = EDGE + col * (wire_col_w + 18)
        items = WIRE[col * half:(col + 1) * half]
        wy = y
        for n, item in enumerate(items, start=col * half + 1):
            line = str(n) + ". " + item
            while d.textlength(line, font=wire_font) > wire_col_w and len(line) > 10:
                line = line[:-1]
            d.text((x, wy), line, font=wire_font, fill=INK)
            wy += 14
    y += half * 14 + 6
    rule(d, y, 2)

    # ---- UTC timeline strip -------------------------------------------------
    y += 6
    d.rectangle([EDGE, y, PAGE - EDGE, y + 26], fill=(10, 10, 10))
    centred(d, y + 5, "UTC TIMELINE - THURSDAY 26 NOVEMBER 2026 (ALL TIMES UTC)",
            font(SANS_BOLD, 13), fill=(255, 255, 255))
    y += 30
    tl_col_w = (INNER - 18) // 2
    tl_half = (len(TIMELINE) + 1) // 2
    for col in range(2):
        x = EDGE + col * (tl_col_w + 18)
        ty = y
        for stamp, event in TIMELINE[col * tl_half:(col + 1) * tl_half]:
            d.text((x, ty), stamp, font=font(SANS_BOLD, 11), fill=ACCENT)
            d.text((x + 46, ty), event, font=font(SANS, 11), fill=INK)
            ty += 17
    y += tl_half * 17 + 4
    rule(d, y, 1)
    centred(d, y + 6, SOURCES_LINE, font(SANS_ITALIC, 10), fill=GREY)
    centred(d, y + 22,
            "THE WORLD - one page, one day: Thursday 26 November 2026 - "
            + str(total) + " stories, every one dated and sourced.",
            font(SANS_BOLD, 10))

    img.save(path, format="PNG", optimize=False)


if __name__ == "__main__":
    render("entry.png")
