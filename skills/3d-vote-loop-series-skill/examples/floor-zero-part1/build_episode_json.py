#!/usr/bin/env python3
"""Build episode.json for the SHORT cut of FLOOR ZERO Part 1 (about 58 s) from the v3 Adam take.

Voice: clips cut from voice/floor_zero_ep01_adam_v3.mp3 at its pauses, laid end to end with short
breaths (B), plus a near-silence before the lights go out and a total silence before the bass drop.
The last line "So, what would you do?" comes from the v2 take (voice/old/v2/), same voice.

Picture: an edit list (edl). Every new shot reuses a camera move of the 99 s version ("cam", in the
old timeline) and a story moment ("st", old timeline: doors, counter, lights, hero, eyes), so the
scenes and look are unchanged. Both advance 1:1 inside a shot. "fov" punches in, "sc"/"grade"
override the scene set / colour grade of the camera move.
Captions: (CAPTION, number of transcript tokens) from voice/words_v3.txt.
The 99 s version's builder is build_episode_json_v2.py."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
TOK = [(float(a), float(b), w) for a, b, w in re.findall(r"(\d+\.\d\d)-(\d+\.\d\d) (\S+)", open(os.path.join(HERE, "voice/words_v3.txt")).read())]
V3, V2 = "voice/floor_zero_ep01_adam_v3.mp3", "voice/old/v2/floor_zero_ep01_adam_v2.mp3"
B = .13

# (src_in, src_out, voice_text, [(caption, n_tokens)], extra)
CLIPS = [
    (0.00, 2.90, "The elevator in your building has a new button.", [("THE ELEVATOR", 2), ("IN YOUR BUILDING", 3), ("HAS A NEW", 3), ("BUTTON.", 1)], {}),
    (3.70, 5.26, "And it's 2:47 in the morning.", [("AND IT'S", 2), ("2:47", 2), ("IN THE MORNING.", 3)], {}),
    (5.78, 6.92, "You're completely alone.", [("YOU'RE", 1), ("COMPLETELY ALONE.", 2)], {}),
    (7.40, 8.28, "Your phone is dying.", [("YOUR PHONE", 2), ("IS DYING.", 2)], {}),
    (8.68, 9.48, "There's no signal,", [("THERE'S NO SIGNAL,", 3)], {}),
    (9.82, 11.40, "and the stairs are chained shut.", [("AND THE STAIRS", 3), ("ARE CHAINED SHUT.", 3)], {}),
    (12.10, 13.10, "So you step inside,", [("SO YOU", 2), ("STEP INSIDE,", 2)], {}),
    (13.48, 17.14, "and right below floor one, there's a button that wasn't there yesterday.", [("AND RIGHT BELOW", 3), ("FLOOR 1,", 2), ("THERE'S A BUTTON", 3), ("THAT WASN'T THERE", 3), ("YESTERDAY.", 1)], {}),
    (17.72, 18.86, "A glowing zero,", [("A GLOWING ZERO,", 3)], {}),
    (19.44, 20.46, "and you press it.", [("AND YOU", 2), ("PRESS IT.", 2)], {}),
    (20.94, 21.82, "The doors close,", [("THE DOORS CLOSE,", 3)], {}),
    (22.18, 23.76, "the counter starts going down,", [("THE COUNTER", 2), ("STARTS GOING DOWN,", 3)], {}),
    (23.96, 26.28, "and on the wall, there's a note in handwriting.", [("AND ON", 2), ("THE WALL,", 2), ("THERE'S A NOTE", 3), ("IN HANDWRITING.", 2)], {}),
    (27.08, 27.74, "Rule one,", [("RULE ONE.", 2)], {"rule": {"n": 1, "text": "NEVER PRESS TWICE"}}),
    (28.52, 29.92, "never press a floor twice.", [("NEVER PRESS", 2), ("A FLOOR TWICE.", 3)], {}),
    (30.80, 31.18, "Rule two,", [("RULE TWO.", 2)], {"rule": {"n": 2, "text": "DOORS OPEN 10 SECONDS"}}),
    (31.70, 33.74, "the doors stay open for ten seconds.", [("THE DOORS", 2), ("STAY OPEN", 2), ("FOR 10 SECONDS.", 3)], {}),
    (34.44, 34.98, "Rule three,", [("RULE THREE.", 2)], {"rule": {"n": 3, "text": "IF BELOW ZERO..."}}),
    (35.54, 37.10, "if the counter goes below zero,", [("IF THE COUNTER", 3), ("GOES BELOW", 2), ("ZERO...", 1)], {}),
    (37.72, 39.30, "and the rest is torn off.", [("AND THE REST", 3), ("IS TORN OFF.", 3)], {}),
    (39.84, 40.00, "Ding.", [("DING.", 1)], {}),
    (40.88, 41.40, "Floor zero,", [("FLOOR ZERO.", 2)], {}),
    (41.94, 43.90, "a school hallway you've never seen,", [("A SCHOOL HALLWAY", 3), ("YOU'VE NEVER SEEN.", 3)], {}),
    (44.24, 46.18, "the clock frozen at 2:47,", [("THE CLOCK", 2), ("FROZEN", 1), ("AT 2:47.", 3)], {}),
    (46.84, 48.20, "and then the lights go out.", [("AND THEN", 2), ("THE LIGHTS", 2), ("GO OUT.", 2)], {}),
    (48.50, 49.70, "One row at a time,", [("ONE ROW", 2), ("AT A TIME.", 3)], {}),
    (49.88, 52.26, "and the counter now says minus one.", [("AND THE COUNTER", 3), ("NOW SAYS", 2), ("MINUS ONE.", 2)], {}),
    (52.70, 56.44, "And at the end of the hallway, two pale eyes are watching you,", [("AND AT", 2), ("THE END", 2), ("OF THE HALLWAY,", 3), ("TWO PALE EYES", 3), ("ARE WATCHING YOU,", 3)], {}),
    (56.70, 59.00, "getting closer every time the lights blink.", [("GETTING CLOSER", 2), ("EVERY TIME", 2), ("THE LIGHTS BLINK.", 3)], {}),
    (59.68, 60.26, "Ten seconds.", [("10 SECONDS.", 2)], {}),
    (60.82, 61.12, "Five,", [("5.", 1)], {}),
    (61.56, 62.56, "the doors are closing.", [("THE DOORS", 2), ("ARE CLOSING.", 2)], {}),
    (63.20, 65.82, "So do you stay in the elevator or run for the exit?", [("SO DO YOU", 3), ("STAY IN", 2), ("THE ELEVATOR", 2), ("OR RUN", 2), ("FOR THE EXIT?", 3)], {}),
]
VOTE_CLIP = (93.36, 94.76, "So, what would you do?", [("SO, WHAT", 93.36), ("WOULD YOU DO?", 94.24)])   # v2 take, chunk word starts
NEAR_SIL, TOTAL_SIL, COUNT_GAP, TAIL = .55, .6, 2.0, .95

# ---------- voice placement ----------
place, t = [], 0.0
for i, (a, b, *_rest) in enumerate(CLIPS):
    if i == 24: t += NEAR_SIL                     # "and then the lights go out."
    if i == 26: t += TOTAL_SIL                    # "and the counter now says minus one." starts on the bass drop
    if i == 30: t = place[29] + COUNT_GAP         # "Five," lands 2 s after "Ten seconds." (ticks 9-6 between)
    place.append(round(t, 3)); t += b - a + B
VOTE_T = round(t, 3)
FINAL_HIT = round(VOTE_T + VOTE_CLIP[1] - VOTE_CLIP[0] + .12, 3)
END = round(FINAL_HIT + TAIL, 2)
C = lambda n: place[n - 1]                         # start of clip n (1-based)


def word_t(n, src):                                # new time of a word of clip n, by its source time
    return round(C(n) + src - CLIPS[n - 1][0], 3)


def chunks(pl, a, b, spec):
    toks = [x for x in TOK if a - .06 <= x[0] < b]
    assert sum(n for _, n in spec) == len(toks), (a, [w for *_, w in toks], spec)
    out, k = [], 0
    for cap, n in spec:
        out.append({"t": round(pl + toks[k][0] - a, 2), "caption": cap}); k += n
    out[0]["t"] = pl
    return out


lines = []
for i, (a, b, text, spec, extra) in enumerate(CLIPS):
    l = {"t": place[i], "voice": text, "src": [a, b], "file": V3, "chunks": chunks(place[i], a, b, spec)}
    l.update(extra); lines.append(l)
for x, y in zip(lines, lines[1:]):
    assert x["t"] + x["src"][1] - x["src"][0] <= y["t"] + .01, (x["voice"], y["voice"])

# ---------- picture: edit list ----------
press_new = word_t(10, 20.14)                      # "press"
minus_new = word_t(27, 51.38)                      # "minus"
blink_new = word_t(29, 58.68)                      # "blink"
E = [   # (new start, cam = old camera time, st = old story time or None for cam, extras)
    (0.0, 0.2, None, {}),                                              # lobby push on the elevator
    (1.45, 20.9, 20.9, {}),                                         # the panel: a new glowing 0
    (C(2), 2.4, None, {}),                                             # wide empty lobby
    (C(3), 5.6, None, {}),                                             # hero alone, reflection
    (C(4), 8.7, None, {}),                                             # phone 4%
    (C(5), 11.9, None, {}),                                            # NO SIGNAL
    (C(6), 15.0, None, {}),                                            # chained stair door
    (C(7), 18.3, None, {}),                                            # doors open, you step inside
    (C(8), 20.4, 19.6, {"sc": "LC"}),                                  # panel
    (C(8) + 1.9, 24.6, 21.2, {}),                                      # inside the cabin, looking out at the lobby
    (C(9), 21.6, 21.0, {"fov": 40}),                                   # the glowing zero, closer
    (C(10), 22.8, 23.2 - (press_new - C(10)), {}),                     # finger presses 0 on "press"
    (C(11), 24.6, 24.6, {}),                                           # doors close behind you
    (C(12), 26.5, 26.6, {}),                                           # counter 3, 2
    (C(13), 28.0, 28.4, {"fov": 38}),                                  # counter 1, punch-in
    (C(13) + 1.0, 29.7, 29.7, {}),                                     # the note on the wall
    (C(14), 31.8, 31.8, {}),                                           # rule 1
    (C(15), 32.6, 32.6, {"fov": 36}),
    (C(16), 34.0, 34.0, {}),                                           # rule 2
    (C(17) + .9, 35.6, 35.6, {"fov": 36}),
    (C(18), 37.0, 37.0, {}),                                           # rule 3
    (C(19) + .7, 38.2, 38.2, {"fov": 38}),
    (C(20), 39.3, 39.3, {}),                                           # torn edge
    (C(21) - .25, 42.3, 42.3, {}),                                     # counter 0, ding
    (C(22) + .1, 43.6, 43.6, {}),                                      # doors open on floor 0
    (C(23) + .2, 46.6, 46.6, {}),                                      # school hallway dolly
    (C(23) + 1.2, 52.6, 52.6, {}),                                     # the backpack, FLOOR -1 (1 s, no voice about it)
    (C(23) + 2.2, 56.2, 56.2, {}),                                     # the stopped clock
    (C(25) - NEAR_SIL - .1, 58.6, 58.6, {}),                           # wide, near-silence
    (C(25), 60.0, 60.0, {}),                                           # SPECTACLE: lights out row by row
    (C(27), 63.1, 64.0 - (minus_new - C(27)), {}),                     # counter flicks to -1 on "minus"
    (minus_new - .3, 63.1 + minus_new - .3 - C(27), 63.7, {"fov": 34}),  # punch-in on -1
    (C(28), 66.6, 66.6, {}),                                           # far end of the dark hallway
    (C(28) + 1.8, 80.5, 72.2, {}),                                     # the eyes
    (C(29), 70.6, 73.0, {}),                                           # over the shoulder, a blink, closer
    (C(29) + 1.25, 84.7, 84.4 - (blink_new - C(29) - 1.25), {}),       # eyes again, closer, on "blink"
    (C(30), 75.6, 75.6, {}),                                           # door timer 10
    (C(30) + .8, 80.5, 82.3, {}),                                      # eyes
    (C(30) + 1.4, 82.7, 82.7, {}),                                     # EXIT sign
    (C(31) - .2, 87.3, 87.3, {}),                                      # timer 5
    (C(32), 85.9, 85.9, {}),                                           # the doors start closing
    (C(33), 88.7, 88.7, {}),                                           # vote wide: both pills
    (word_t(33, 63.98), 85.9, 88.6, {}),                               # the elevator (pill 1)
    (word_t(33, 64.44) + .35, 82.7, 88.6, {}),                         # the EXIT sign (pill 2)
    (VOTE_T - .1, 91.5, 91.5, {}),                                     # wide again, both pills: "What would you do?"
]
edl = []
for tt, cam, st, ex in E:
    e = {"t": round(tt, 3), "cam": cam, "st": round(cam if st is None else st, 3)}
    e.update(ex); edl.append(e)
assert all(a["t"] < b["t"] for a, b in zip(edl, edl[1:])), "edl out of order"
durs = [round(b["t"] - a["t"], 2) for a, b in zip(edl, edl[1:])] + [round(END - edl[-1]["t"], 2)]


def new_of(story):                                 # new time at which an old story moment is shown, or None
    for e, dd in zip(edl, durs):
        if e["st"] <= story < e["st"] + dd: return round(e["t"] + story - e["st"], 3)
    return None


tick_t = [C(30)] + [round(C(30) + .4 * k, 3) for k in (1, 2, 3, 4)] + [C(31), round(C(32) + .35, 3), round(C(32) + .8, 3)]
ticks = [[x, n] for x, n in zip(tick_t, [10, 9, 8, 7, 6, 5, 4, 3])]
d = {
    "series": "FLOOR ZERO", "episode": 1, "look": "premium3d", "cut": "short", "previous_vote_winner": None,
    "voice_file": V3,
    "ticking_number": "elevator floor counter (3,2,1,0,-1) + door timer 10..3 + HUD clock",
    "lines": lines,
    "edl": edl,
    "hud": [[0, "2:47 AM · LOBBY"], [C(7), "2:48 AM · ELEVATOR"], [edl[24]["t"], "2:47 AM · FLOOR 0"], [minus_new, "2:47 AM · FLOOR -1"]],
    "rule_window": [C(14), round(C(21) - .25, 3)],
    "rule_recall": None,
    "ticks": ticks,
    "wide_shot_t": C(2),
    "spectacle": {"t": C(25), "duration": round(C(27) - C(25), 2)},
    "clue": {"t": C(23) + 1.2, "what": "identical backpack on the hallway floor, tag FLOOR -1, 1 s, never mentioned"},
    "audio": {
        "cuts": [e["t"] for e in edl[1:]],
        "booms": [word_t(9, 18.40), word_t(22, 40.88), minus_new, word_t(28, 54.54)],   # "zero", "Floor zero", "minus", "two pale eyes"
        "ding": round(C(21) - .2, 3),
        "door_open": [x for x in (new_of(18.0), new_of(43.7)) if x is not None],
        "door_shut": [C(11), round(C(11) + 1.1, 3)],
        "door_grind": C(32),
        "descent": [C(12), round(C(21) - .3, 3)],
        "counter_blips": [x for x in (new_of(26.4), new_of(27.4), new_of(28.4)) if x is not None],
        "rustle": round(C(13) + 1.0, 3),
        "tear": round(word_t(20, 38.72) - .1, 3),
        "near_silence": [round(C(25) - NEAR_SIL - .1, 3), C(25)],
        "lights_on": C(25),
        "silence": [round(C(27) - TOTAL_SIL - .05, 3), C(27)],
        "drop": C(27),
        "eyes": C(28),
        "blinks": [[x, round(x + .2, 3)] for x in (new_of(73.8), new_of(84.4)) if x is not None],
        "vote": C(33),
        "final_hit": FINAL_HIT,
    },
    "vote": {
        "t": VOTE_T, "src": [VOTE_CLIP[0], VOTE_CLIP[1]], "file": V2, "spoken": VOTE_CLIP[2], "caption": "WHAT WOULD YOU DO?",
        "chunks": [{"t": round(VOTE_T + s - VOTE_CLIP[0], 2), "caption": c} for c, s in VOTE_CLIP[3]],
        "pills_from": C(33),
        "options": [
            {"n": 1, "verb": "STAY IN", "tag": "the elevator", "anchor": "elevator", "pulls_on": "protection",
             "next_opens": "Losing EXIT branch first; then the doors shut, counter -1,-2,-3, parking level -3, car running with nobody inside, barrier lifts. New vote: GET IN THE CAR / FOLLOW THE YELLOW LINES."},
            {"n": 2, "verb": "RUN FOR EXIT", "tag": "the EXIT sign", "anchor": "exit_sign", "pulls_on": "escape",
             "next_opens": "Losing STAY IN branch first; then you burst into a stairwell where every painted floor number says 0, bulbs die below you. New vote: GO UP / GO DOWN."},
        ],
    },
    "end": END,
}
json.dump(d, open(os.path.join(HERE, "episode.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("end", END, "| vote", VOTE_T, "| shots", len(edl), "| shot lengths min %.2f max %.2f" % (min(durs), max(durs)))
print("long shots:", [(edl[i]["t"], durs[i]) for i in range(len(durs)) if durs[i] > 2.05])
print("audio", {k: v for k, v in d["audio"].items() if k in ("door_open", "counter_blips", "blinks")})
print("sections: setup", C(2), "elevator", C(7), "rules", C(14), "floor0", C(22), "spectacle", C(25), "eyes", C(28), "vote", C(33))
