"""Shipping AI Code README graphics: the cover, and the line a piece of work moves along.

The cover names the four stages (plan, track, build, check) and the rule that holds each. The line
shows one piece of work from the plan to the live site, with the two reviews that are never the builder.
The tracker is a simplified one, drawn from the training platform's: real pieces of work, in plain
words, with nothing private in them.
"""
import pathlib
import sys
from kit import *  # noqa: F403

OUT = sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).resolve().parent.parent / "assets")
CARD = LILAC  # the site's lilac tone, unused by the other five cards


def hero():
    """The four stages, each with the rule that holds it."""
    css = (
        ".row{opacity:0;animation:rise .7s cubic-bezier(.16,1,.3,1) forwards}"
        ".r1{animation-delay:.4s}.r2{animation-delay:.9s}.r3{animation-delay:1.4s}.r4{animation-delay:1.9s}"
        "@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}"
    )
    p = PAPER
    b = []
    x, w = 648, 560
    split = x + 150                      # where the rule's column starts
    b.append(text(x + 22, 112, "STAGE", size=13.5, weight=700, fill=p, ls=2.2, opacity=.6))
    b.append(text(split + 22, 112, "THE RULE", size=13.5, weight=700, fill=p, ls=2.2))
    stages = [
        ("01", "PLAN", "Every decision written down first"),
        ("02", "TRACK", "Every change names its tracker row"),
        ("03", "BUILD", "One owner per piece, start to finish"),
        ("04", "CHECK", "Nothing ships on its builder's word"),
    ]
    top, step, h = 136, 96, 80
    for i, (num, stage, rule) in enumerate(stages):
        y = top + i * step
        b.append(f"<g class='row r{i+1} anim'>")
        b.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='14' fill='{p}' fill-opacity='.07'/>")
        b.append(f"<rect x='{split}' y='{y}' width='{x + w - split}' height='{h}' rx='14' fill='{p}'/>")
        b.append(text(x + 22, y + h / 2 + 5, num, size=13, weight=700, fill=p, ls=1.6, opacity=.55))
        b.append(text(x + 52, y + h / 2 + 6, stage, size=16, weight=700, fill=p, ls=2.2, opacity=.9))
        b.append(f"<path d='M{split - 25} {y + h / 2} h12 m-5 -5 l5 5 l-5 5' fill='none' stroke='{p}' stroke-opacity='.55' "
                 f"stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>")
        b.append(text(split + 22, y + h / 2 + 6, rule, size=17, weight=600, fill=INK))
        b.append("</g>")
    return agent_hero(card=CARD, eyebrow_fill=p, label="ENGINEERING", name=["Shipping", "AI Code"],
                      subtitle=["Planned before it's built.", "Checked before it ships."],
                      right="\n".join(b), css=css, eyebrow="HOW I BUILD", name_size=88, name_lh=98,
                      title="Shipping AI Code: planned before it's built, checked before it ships.",
                      desc="Four stages, each with the rule that holds it. Plan: every decision written down first. "
                           "Track: every change names its tracker row. Build: one owner per piece, start to finish. "
                           "Check: nothing ships on its builder's word.")


def line(theme):
    """One piece of work, from the plan to the live site. The two reviews are marked."""
    t = THEMES[theme]
    W, H = 1200, 810
    panel = PAPER if theme == "light" else "#161616"
    node = t["panel"] if theme == "light" else "#222221"
    css = "@media (prefers-reduced-motion: reduce){.lit{display:none}}"
    cols = [64, 340, 616, 892]
    cw, ch = 244, 162
    r1, r2 = 206, 532
    nodes = [
        (cols[0], r1, "01", "Plan", ["The goal and every", "decision, written down", "before any code"]),
        (cols[1], r1, "02", "Track", ["One row per piece, with a", "status anyone can read"]),
        (cols[2], r1, "03", "Brief", ["The goal, the limits and", "what done looks like"]),
        (cols[3], r1, "04", "Build", ["One agent owns it, with", "tests that try to break it"]),
        (cols[3], r2, "05", "Test", ["Every check and test the", "change could break, picked", "by the system"]),
        (cols[2], r2, "06", "Review", ["A second AI, from another", "company, reads the code"]),
        (cols[1], r2, "07", "Click through", ["Signed in as each kind of", "user, it does what the", "change lets them do"]),
        (cols[0], r2, "08", "Release", ["Merged once every check", "passes. Its tracker row", "is marked done"]),
    ]
    reviewers = {"06", "07"}
    b = ["<defs><filter id='lift' x='-10%' y='-10%' width='120%' height='130%'><feDropShadow dx='0' dy='6' stdDeviation='9' flood-color='#161616' flood-opacity='.07'/></filter></defs>",
         f"<rect width='{W}' height='{H}' rx='24' fill='{panel}'/>",
         f"<rect x='.5' y='.5' width='{W-1}' height='{H-1}' rx='24' fill='none' stroke='{t['ink']}' stroke-opacity='.08'/>"]
    b.append(text(64, 76, "ONE PIECE OF WORK, START TO FINISH", size=15, weight=700, fill=RED, ls=2.4))
    b.append(text(62, 128, "From a line on the tracker to the live site.", size=38, weight=600, fill=t["ink"], ls=-1))
    ln = t["ink"]

    def arrow(x1, y1, x2, y2):
        return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{ln}' stroke-opacity='.35' stroke-width='2'/>"

    def head(x, y, d):
        pts = {"r": f"{x},{y} {x-9},{y-6} {x-9},{y+6}", "l": f"{x},{y} {x+9},{y-6} {x+9},{y+6}", "d": f"{x},{y} {x-6},{y-9} {x+6},{y-9}"}[d]
        return f"<polygon points='{pts}' fill='{ln}' fill-opacity='.55'/>"
    mid = ch / 2
    for i in range(3):
        x1, x2 = cols[i] + cw, cols[i + 1]
        b.append(arrow(x1, r1 + mid, x2 - 2, r1 + mid)); b.append(head(x2, r1 + mid, "r"))
    b.append(arrow(cols[3] + cw / 2, r1 + ch, cols[3] + cw / 2, r2 - 2)); b.append(head(cols[3] + cw / 2, r2, "d"))
    for i in (3, 2, 1):
        x1, x2 = cols[i], cols[i - 1] + cw
        b.append(arrow(x1, r2 + mid, x2 + 2, r2 + mid)); b.append(head(x2, r2 + mid, "l"))
    # the way back: a hold returns the change to its builder, once
    hx, hy = cols[1] + 40, r1 + ch + 44
    back = cols[3] + 44                  # where the hold re-enters the builder, clear of the down arrow
    for rx in (cols[2] + cw / 2, cols[1] + cw / 2):
        b.append(f"<path d='M{rx} {r2} V{hy + 36}' stroke='{RED}' stroke-opacity='.7' stroke-width='2' stroke-dasharray='4 5' fill='none'/>")
    b.append(f"<path d='M{hx + cw + 280} {hy + 18} H{back} V{r1 + ch + 2}' stroke='{RED}' stroke-opacity='.7' stroke-width='2' stroke-dasharray='4 5' fill='none'/>")
    b.append(f"<polygon points='{back},{r1 + ch} {back - 6},{r1 + ch + 9} {back + 6},{r1 + ch + 9}' fill='{RED}' fill-opacity='.8'/>")
    b.append(f"<rect x='{hx}' y='{hy}' width='{cw + 280}' height='36' rx='18' fill='{panel}' stroke='{RED}' stroke-opacity='.55' stroke-dasharray='4 4'/>")
    b.append(text(hx + 20, hy + 23.5, "Hold: one of six serious problems. Back to the builder.", size=15.5, weight=500, fill=t["soft"]))
    for (x, y, num, name, body) in nodes:
        rev = num in reviewers
        stroke = f" stroke='{RED}' stroke-width='2'" if rev else f" stroke='{t['ink']}' stroke-opacity='.10'"
        shadow = " filter='url(#lift)'" if theme == "light" else ""
        b.append(f"<rect x='{x}' y='{y}' width='{cw}' height='{ch}' rx='16' fill='{node}'{stroke}{shadow}/>")
        b.append(text(x + 22, y + 34, num, size=14, weight=700, fill=RED if rev else t["ink"], ls=1.6, opacity=1 if rev else .55))
        if rev:
            b.append(text(x + cw - 20, y + 34, "NOT THE BUILDER", size=12, weight=700, fill=RED, ls=1.6, anchor="end"))
        b.append(text(x + 22, y + 70, name, size=27, weight=600, fill=t["ink"], ls=-.6))
        b.append(lines(x + 22, y + 100, body, size=16, lh=22, weight=500, fill=t["soft"], opacity=.95))
    b.append(lit(nodes, cols, cw, ch, r1, r2, reviewers))
    b.append(lines(64, H - 62, ["Each review runs once. Only the six serious kinds of problem can hold a release; everything",
                                "else a reviewer finds is filed as a bug and fixed in the stream of work, never in the way of it."],
                   size=16, lh=24, weight=500, fill=t["muted"]))
    return svg(W, H, "\n".join(b), css=css,
               title="One piece of work, from a line on the tracker to the live site",
               desc="Eight steps. 1 Plan: the goal and every decision, written down before any code. 2 Track: one row "
                    "per piece, with a status anyone can read. 3 Brief: the goal, the limits and what done looks like. "
                    "4 Build: one agent owns it, with tests that try to break it. 5 Test: every check and test the change "
                    "could break, picked by the system. 6 Review: a second AI, from another company, reads the code. "
                    "7 Click through: signed in as each kind of user, it does what the change lets them do. Steps 6 and 7 "
                    "are marked not the builder. A hold, one of six serious problems, sends the change back to the "
                    "builder. 8 Release: merged once every check passes, and its tracker row is marked done.")


def lit(nodes, cols, cw, ch, r1, r2, reviewers):
    """Overlays that light each step in order, dwell on the two reviews, then reset."""
    T, fade, draw = 15.0, 0.25, 0.45
    off_at, off_end = 13.0, 13.6
    k = lambda sec: f"{sec / T:.4f}"
    anim = lambda attr, values, times: (f"<animate attributeName='{attr}' dur='{T}s' repeatCount='indefinite' "
                                        f"values='{values}' keyTimes='{';'.join(times)}'/>")
    on_off = lambda s0, ramp: anim("opacity", "0;0;1;1;0;0", ["0", k(s0), k(s0 + ramp), k(off_at), k(off_end), "1"])
    mid = ch / 2
    conns = [(cols[i] + cw, r1 + mid, cols[i + 1] - 2, r1 + mid) for i in range(3)]
    conns.append((cols[3] + cw / 2, r1 + ch, cols[3] + cw / 2, r2 - 2))
    conns += [(cols[i], r2 + mid, cols[i - 1] + cw + 2, r2 + mid) for i in (3, 2, 1)]
    out, s = ["<g class='lit'>"], 0.4
    for i, (x, y, num, name, body) in enumerate(nodes):
        rev = num in reviewers
        out.append(f"<rect x='{x-6}' y='{y-6}' width='{cw+12}' height='{ch+12}' rx='21' fill='{RED}' opacity='0'>"
                   + anim("opacity", f"0;0;{.14 if rev else .08};0;0", ["0", k(s), k(s + .2), k(s + 1.2), "1"]) + "</rect>")
        out.append(f"<rect x='{x}' y='{y}' width='{cw}' height='{ch}' rx='16' fill='none' stroke='{RED}' stroke-width='2.5' opacity='0'>"
                   + on_off(s, fade) + "</rect>")
        dwell = 1.6 if rev else 0.8
        if i < len(conns):
            x1, y1, x2, y2 = conns[i]
            L = abs(x2 - x1) + abs(y2 - y1)
            c0 = s + dwell
            out.append(f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{RED}' stroke-width='2.5' "
                       f"stroke-dasharray='{L:.0f} {L:.0f}' stroke-dashoffset='{L:.0f}' opacity='0'>"
                       + anim("stroke-dashoffset", f"{L:.0f};{L:.0f};0;0", ["0", k(c0), k(c0 + draw), "1"])
                       + on_off(c0, 0.01) + "</line>")
            s = c0 + draw
    out.append("</g>")
    return "\n".join(out)


# The example tracker, drawn from the training platform's: status, id, feature, level, where it stands.
ROWS = [
    ("NEEDS RYAN", "TEAM-006", "Who counts as at risk", "shared",
     ["Built on the team page. Waiting on me: behind", "on the work, or never started?"]),
    ("IN PROGRESS", "SEAT-004", "Move to a later cohort", "shared",
     ["Moves in the app. Not proven yet: the sales", "records following the move."]),
    ("BUILT", "TEAM-003", "Team dashboard", "shared",
     ["Live. An admin sees who has started and who", "hasn't. Not proven yet for view-only admins."]),
    ("DONE", "PAY-001", "Pay by card", "sensitive",
     ["Live and proven: paid with a test card and read", "back from the payment provider."]),
    ("DONE", "SIGN-001", "One sign-in for every program", "sensitive",
     ["Live and proven, on a phone and a laptop."]),
    ("DONE", "CERT-001", "Certificate on completion", "small",
     ["Live and proven: issued the moment a program", "says the person has finished."]),
    ("NOT STARTED", "MSG-002", "Welcome emails", "small", ["Waits on my review of every automatic email."]),
]
CHIP = {"NEEDS RYAN": RED, "IN PROGRESS": LILAC, "BUILT": NAVY, "DONE": FOREST, "NOT STARTED": None}


def tracker(theme):
    """An example tracker's Features tab: one row per piece, status first, in plain words."""
    t = THEMES[theme]
    W, H = 1200, 960
    panel = PAPER if theme == "light" else "#161616"
    sheet = t["panel"] if theme == "light" else "#1f1f1e"
    b = [f"<rect width='{W}' height='{H}' rx='24' fill='{panel}'/>",
         f"<rect x='.5' y='.5' width='{W-1}' height='{H-1}' rx='24' fill='none' stroke='{t['ink']}' stroke-opacity='.08'/>"]
    b.append(text(64, 76, "AN EXAMPLE", size=15, weight=700, fill=RED, ls=2.4))
    b.append(text(62, 128, "One row per piece. Status first, in plain words.", size=38, weight=600, fill=t["ink"], ls=-1))
    b.append(text(64, 166, "Simplified from the tracker for a training platform: sign in, buy seats, earn a certificate.", size=17, weight=500, fill=t["muted"]))
    x0, y0, w = 48, 200, W - 96
    head, rh, tabs = 46, 76, 52
    h = head + rh * len(ROWS) + tabs
    b.append(f"<rect x='{x0}' y='{y0}' width='{w}' height='{h}' rx='14' fill='{sheet}' stroke='{t['ink']}' stroke-opacity='.10'/>")
    cols = {"status": x0 + 20, "id": x0 + 168, "feature": x0 + 282, "level": x0 + 540, "where": x0 + 650}
    for key, label in (("status", "STATUS"), ("id", "ID"), ("feature", "FEATURE"), ("level", "LEVEL"), ("where", "WHERE IT STANDS")):
        b.append(text(cols[key], y0 + 29, label, size=12.5, weight=700, fill=t["muted"], ls=1.6))
    b.append(f"<line x1='{x0}' y1='{y0 + head}' x2='{x0 + w}' y2='{y0 + head}' stroke='{t['ink']}' stroke-opacity='.14'/>")
    for i, (status, rid, feat, level, where) in enumerate(ROWS):
        top = y0 + head + i * rh
        mid = top + rh / 2
        if i:
            b.append(f"<line x1='{x0}' y1='{top}' x2='{x0 + w}' y2='{top}' stroke='{t['ink']}' stroke-opacity='.07'/>")
        fill = CHIP[status]
        cw = 124
        if fill:
            b.append(f"<rect x='{cols['status']}' y='{mid - 15}' width='{cw}' height='30' rx='15' fill='{fill}'/>")
            b.append(text(cols["status"] + cw / 2, mid + 4.5, status, size=12, weight=700, fill=PAPER, ls=1.2, anchor="middle"))
        else:
            b.append(f"<rect x='{cols['status'] + .5}' y='{mid - 14.5}' width='{cw - 1}' height='29' rx='14.5' fill='none' stroke='{t['ink']}' stroke-opacity='.28'/>")
            b.append(text(cols["status"] + cw / 2, mid + 4.5, status, size=12, weight=700, fill=t["muted"], ls=1.2, anchor="middle"))
        b.append(text(cols["id"], mid + 5.5, rid, size=15.5, weight=600, fill=t["soft"], ls=.4))
        b.append(text(cols["feature"], mid + 6, feat, size=17, weight=600, fill=t["ink"]))
        b.append(text(cols["level"], mid + 5.5, level, size=15, weight=600, fill=RED if level == "sensitive" else t["soft"]))
        if len(where) == 2:
            b.append(lines(cols["where"], mid - 6, where, size=16, lh=23, weight=500, fill=t["soft"]))
        else:
            b.append(text(cols["where"], mid + 5.5, where[0], size=16, weight=500, fill=t["soft"]))
    # the sheet's tabs, Features open
    ty = y0 + head + rh * len(ROWS)
    b.append(f"<line x1='{x0}' y1='{ty}' x2='{x0 + w}' y2='{ty}' stroke='{t['ink']}' stroke-opacity='.14'/>")
    tx = x0 + 20
    for j, name in enumerate(("Features", "Decisions", "Progress")):
        tw = 22 + len(name) * 9.2
        if j == 0:
            b.append(f"<rect x='{tx}' y='{ty + 10}' width='{tw}' height='32' rx='8' fill='{RED}' fill-opacity='.12'/>")
        b.append(text(tx + 11, ty + 31.5, name, size=15, weight=700 if j == 0 else 500, fill=RED if j == 0 else t["muted"]))
        tx += tw + 14
    b.append(lines(64, H - 62, ["Every change to the product names its row in its description, \u201cTracker feature: Team dashboard (TEAM-003)\u201d,",
                                "and a check fails any change that doesn't. The owner updates its row in the same sitting."],
                   size=16, lh=24, weight=500, fill=t["muted"]))
    return svg(W, H, "\n".join(b),
               title="An example tracker: one row per piece, status first, in plain words",
               desc="The Features tab of a tracker, simplified from the one for a training platform where people sign in, "
                    "a company buys seats for its team, and each person earns a certificate. Columns: status, id, feature, "
                    "level, where it stands. Needs Ryan, TEAM-006, who counts as at risk, shared: built on the team page, "
                    "waiting on me: behind on the work, or never started. In progress, SEAT-004, move to a later "
                    "cohort, shared: moves in the app, not proven yet: the sales records following the move. Built, "
                    "TEAM-003, team dashboard, shared: live, an admin sees who has started and who hasn't, not proven yet "
                    "for view-only admins. Done, PAY-001, pay by card, sensitive: live and proven, paid with a test card "
                    "and read back from the payment provider. Done, SIGN-001, one sign-in for every program, sensitive: "
                    "live and proven on a phone and a laptop. Done, CERT-001, certificate on completion, small: live and "
                    "proven, issued the moment a program says the person has finished. Not started, MSG-002, welcome emails, "
                    "small: waits on my review of every automatic email. Tabs: Features, Decisions, "
                    "Progress. Every change to the product names its row in its description, and a check fails any change "
                    "that doesn't. The owner updates its row in the same sitting.")


def database(theme):
    """Data model first: the same facts kept feature by feature (copies) and planned first (one home, linked).

    Six generic tables, simplified from the training platform the tracker comes from: nothing like its real
    schema, only the idea."""
    t = THEMES[theme]
    W, H = 1200, 950
    panel = PAPER if theme == "light" else "#161616"
    node = t["panel"] if theme == "light" else "#222221"
    ink = t["ink"]
    b = [f"<rect width='{W}' height='{H}' rx='24' fill='{panel}'/>",
         f"<rect x='.5' y='.5' width='{W-1}' height='{H-1}' rx='24' fill='none' stroke='{ink}' stroke-opacity='.08'/>"]
    b.append(text(64, 76, "AN EXAMPLE", size=15, weight=700, fill=RED, ls=2.4))
    b.append(text(62, 128, "Every fact gets one home. Everything else points to it.", size=38, weight=600, fill=ink, ls=-1))
    b.append(text(64, 166, "Simplified from a training platform: people, the companies that buy their seats, and the programs they finish.",
                  size=17, weight=500, fill=t["muted"]))

    HEAD, ROW = 42, 30

    def box(x, y, w, name, fields, *, copies=(), links=()):
        """A table: its name on a header strip, then one row per field. Copies are tinted red;
        a field that points to another table is marked with a dot on the box's edge."""
        h = HEAD + ROW * len(fields) + 10
        r = 12
        out = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{node}' stroke='{ink}' stroke-opacity='.14'/>",
               f"<path d='M{x} {y + HEAD} V{y + r} Q{x} {y} {x + r} {y} H{x + w - r} Q{x + w} {y} {x + w} {y + r} V{y + HEAD} Z' "
               f"fill='{ink}' fill-opacity='.06'/>",
               f"<line x1='{x}' y1='{y + HEAD}' x2='{x + w}' y2='{y + HEAD}' stroke='{ink}' stroke-opacity='.10'/>",
               text(x + 18, y + 28, name, size=18, weight=700, fill=ink, ls=-.2)]
        for i, f in enumerate(fields):
            top = y + HEAD + 5 + i * ROW
            if f in copies:
                out.append(f"<rect x='{x + 8}' y='{top + 2}' width='{w - 16}' height='{ROW - 4}' rx='6' fill='{RED}' fill-opacity='.12'/>")
                out.append(text(x + w - 20, top + 20, "COPY", size=11.5, weight=700, fill=RED, ls=1.4, anchor="end"))
            out.append(text(x + 18, top + 20, f, size=15.5, weight=600 if f in links else 500,
                            fill=t["soft"] if f in links else ink))
        return "\n".join(out), h

    def row_mid(y, i):
        return y + HEAD + 5 + i * ROW + ROW / 2

    # Left: each feature keeps its own copy
    lx, lw = 64, 360
    b.append(text(lx, 236, "BUILT FEATURE BY FEATURE", size=13.5, weight=700, fill=RED, ls=2.2))
    b.append(text(lx, 264, "Each feature keeps its own copy.", size=17, weight=500, fill=t["soft"]))
    left = [("Team dashboard", ["person's name", "person's email", "company name"]),
            ("Certificates", ["person's name", "person's email", "program name"]),
            ("Cohort moves", ["person's name", "person's email", "cohort start"])]
    y = 296
    for name, fields in left:
        m, h = box(lx, y, lw, name, fields, copies=("person's name", "person's email"))
        b.append(m)
        y += h + 22
    b.append(lines(lx, 812, ["Someone changes their email. Now there are", "three answers, and nobody knows which is right."],
                   size=16, lh=24, weight=500, fill=t["muted"]))

    b.append(f"<line x1='464' y1='220' x2='464' y2='836' stroke='{ink}' stroke-opacity='.10'/>")

    # Right: planned first, one home per fact, linked
    A, B, C, cw = 504, 732, 960, 176
    b.append(text(A, 236, "DATA MODEL FIRST", size=13.5, weight=700, fill=ink, ls=2.2))
    b.append(text(A, 264, "Each fact is written once. The rest point to it.", size=17, weight=500, fill=t["soft"]))
    tables = {
        "People": (A, 296, ["name", "email"], ()),
        "Companies": (A, 524, ["name"], ()),
        "Seats": (B, 368, ["person", "company", "cohort"], ("person", "company", "cohort")),
        "Certificates": (B, 600, ["seat", "issued on"], ("seat",)),
        "Cohorts": (C, 296, ["program", "start date"], ("program",)),
        "Programs": (C, 524, ["name", "length"], ()),
    }
    geo = {}
    boxes = []
    for name, (x, y, fields, links) in tables.items():
        m, h = box(x, y, cw, name, fields, links=links)
        boxes.append(m)
        geo[name] = (x, y, h)
    ln = ink
    dots = []  # drawn after the boxes, so each sits on the edge it leaves from

    def link(d, end, direction, start):
        sx, sy = start
        ex, ey = end
        pts = {"l": f"{ex},{ey} {ex+9},{ey-6} {ex+9},{ey+6}", "r": f"{ex},{ey} {ex-9},{ey-6} {ex-9},{ey+6}",
               "d": f"{ex},{ey} {ex-6},{ey-9} {ex+6},{ey-9}", "u": f"{ex},{ey} {ex-6},{ey+9} {ex+6},{ey+9}"}[direction]
        dots.append(f"<circle cx='{sx}' cy='{sy}' r='4.5' fill='{ln}'/>")
        return (f"<path d='{d}' fill='none' stroke='{ln}' stroke-opacity='.38' stroke-width='2'/>"
                f"<polygon points='{pts}' fill='{ln}' fill-opacity='.6'/>")

    sx, sy, _ = geo["Seats"]
    px, py, ph = geo["People"]
    cox, coy, coh = geo["Companies"]
    chx, chy, chh = geo["Cohorts"]
    prx, pry, _ = geo["Programs"]
    cex, cey, _ = geo["Certificates"]
    _, _, sh = geo["Seats"]
    pr, cr, kr = row_mid(sy, 0), row_mid(sy, 1), row_mid(sy, 2)
    pe, ce, ke = py + ph / 2, coy + coh / 2, chy + chh / 2
    e1 = A + cw
    b.append(link(f"M{sx} {pr} C{sx - 26} {pr} {e1 + 26} {pe} {e1 + 2} {pe}", (e1, pe), "l", (sx, pr)))
    b.append(link(f"M{sx} {cr} C{sx - 26} {cr} {e1 + 26} {ce} {e1 + 2} {ce}", (e1, ce), "l", (sx, cr)))
    s2 = B + cw
    b.append(link(f"M{s2} {kr} C{s2 + 26} {kr} {C - 26} {ke} {C - 2} {ke}", (C, ke), "r", (s2, kr)))
    mx = C + cw / 2
    b.append(link(f"M{mx} {chy + chh} V{pry - 2}", (mx, pry), "d", (mx, chy + chh)))
    bx = B + cw / 2
    b.append(link(f"M{bx} {cey} V{sy + sh + 2}", (bx, sy + sh), "u", (bx, cey)))
    b.extend(boxes)
    b.extend(dots)
    b.append(lines(A, 812, ["Change an email once, in People, and every", "feature shows the new one."],
                   size=16, lh=24, weight=500, fill=t["muted"]))

    b.append(f"<line x1='64' y1='862' x2='{W - 64}' y2='862' stroke='{ink}' stroke-opacity='.08'/>")
    b.append(lines(64, 898, ["The tables and their links are settled before any feature is built. Then the team dashboard reads",
                             "Seats and People, and a certificate reads its seat. No feature keeps a copy of its own."],
                   size=16, lh=24, weight=500, fill=t["muted"]))
    return svg(W, H, "\n".join(b),
               title="Every fact gets one home. Everything else points to it.",
               desc="An example, simplified from a training platform. Left, built feature by feature: three tables, "
                    "Team dashboard, Certificates and Cohort moves, each keeping its own copy of a person's name and email. "
                    "Someone changes their email and there are three answers. Right, data model first: People holds name "
                    "and email, Companies holds a name, Programs holds a name and length. Seats points to a person, a "
                    "company and a cohort; Cohorts points to a program and holds a start date; Certificates points to a "
                    "seat and holds the date issued. Change an email once, in People, and every feature shows the new one. "
                    "The tables and their links are settled before any feature is built.")


if __name__ == "__main__":
    write_themed(f"{OUT}/database.svg", database)
    write(f"{OUT}/hero.svg", hero())
    write_themed(f"{OUT}/line.svg", line)
    write_themed(f"{OUT}/tracker.svg", tracker)
    print("wrote", OUT)
