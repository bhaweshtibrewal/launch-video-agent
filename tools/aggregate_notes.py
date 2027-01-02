#!/usr/bin/env python3
"""Aggregate per-reel craft notes (JSONL) into counts the skill can be built from.

Usage:
    python3 tools/aggregate_notes.py <notes_dir_or_file> [more ...] [--out report.md] [--json counts.json]
            [--top 40]

Each input line is one JSON object describing how one short video is built
(archetype, hook, structure, transitions, camera, motion, type, colour, sound,
pacing, ending, loop, techniques, tools). The schema is documented in
README.md under "Rebuilding the catalogue".

Privacy: the report never prints the "id" field, so source names and post codes
do not leak into anything built from it. Free-text fields are counted, not copied
in full, apart from short technique names.

A line that is not a JSON object and a field of the wrong type are left out and named (file and line) on stderr.
Exit 2 when nothing was counted: a missing path, no notes at all or only low notes without --include-low.

Only the Python standard library is used.
"""
from __future__ import annotations

import argparse
import collections
import json
import pathlib
import re
import statistics
import sys

# Fixed family lists. Each entry is (family, [patterns]). Patterns are regular
# expressions matched against the lower-cased value, anchored so they only start
# at a word start ("ui" does not match "build"). Two ways to count:
#   primary family: the FIRST family in the list that matches (shares add to 100%)
#   multi-label:    every family that matches (a value can sit in several)
# Order matters for the primary family: specific families come first.
ARCHETYPE_FAMILY_LIST = [
    ("screen escape or portal", ["escapes the phone", "jumps out of", "jump out of", "swallow", "out-of-screen", "out of screen", "portal", "break the letterbox", "teleported into"]),
    ("UI fights back or product as narrator", ["ui fights", "ui as character", "product speaks", "narrator", "first person", "edits a video by itself", "edited by", "self-referential"]),
    ("game or interactive frame", ["game", "gacha", "slot", "boss", "hud", "level-up", "platformer", "whack-a-mole", "interactive", "swipe-to-choose", "dating-app", "quiz", "real-or-fake"]),
    ("document or object as frame", ["boarding-pass", "receipt", "manual", "ticket", "instant-camera", "viewfinder", "map pin", "manga", "crystal ball", "hourglass", "label-collage", "spec-sheet"]),
    ("transformation or outfit switch", ["transformation", "outfit", "costume", "getting-ready", "wardrobe", "makeover", "colourise", "colour burst", "clone", "prop swap", "throne swap"]),
    ("time-box story", ["elevator", "battery-drain", "time-box", "countdown"]),
    ("storyboard or process vs final", ["storyboard", "timeline", "keyframe", "layer panel", "making-of", "process", "breakdown", "painting-to-motion", "sfx"]),
    ("split or stacked A/B comparison", ["a/b", "stacked", "side-by-side", "split stage", "split-screen", "original vs", "original-inset", "model a vs", r"vs ai", "real home", "comparison", "before/after"]),
    ("grid or multi-panel showcase", ["4-up", "grid", "multi-panel", "strip", "four-strip", "parallel-universe"]),
    ("AI prompt or tool demo", ["prompt", "ai tool", "ai editor", "ai agent", "ai saas", "ai audio", "ai voice", "ai workflow", "ai ugc", "ai model", "chat-to", "assistant", "builder", "one-click", "all along", "not real", "asked-the-ai", "edit-your-own", "ai spec"]),
    ("laptop or device in a real room", ["laptop", "desk", "dark room", "dark-room", "monitor", "wall screen", "editor screen", "phone filming", "phone-filmed"]),
    ("phone held into lens", ["phone held", "phone into", "held into lens"]),
    ("hand-made world", ["paper", "cutout", "pencil", "plush", "clay", "collage", "diorama", "cartoon", "felt", "sticker", "stop-motion"]),
    ("gadget or physical product demo", ["gadget", "unboxing", "accessory", "hardware", "wearable", "hands demo", "hands-only", "macro"]),
    ("face hook or talking head", ["face hook", "talking head", "talking-head", "selfie", "to camera", "host", "story-time", "reply-to-comment", "critique"]),
    ("spec ad for a known brand or sponsor", ["spec ad", "spec commercial", "spec piece", "known brand", "concept ad", "sponsored", "channel-surf"]),
    ("story, skit or meme", ["story", "skit", "pov", "meme", "reaction", "parody", "joke", "hot-take", "news-jack", "rant", "vlog"]),
    ("SaaS launch film", ["saas", "launch", "promo", "explainer", "fintech", "b2b"]),
    ("mascot or character", ["mascot", "character", "avatar", "persona"]),
    ("comparison or scoreboard", ["scoreboard", "chart", "benchmark", "ranking", "line-race", "scale comparison"]),
    ("tutorial or how-to", ["tutorial", "how to", "how-to", "glossary", "numbered", "listicle", "tip", "lesson", "walkthrough", "checklist"]),
    ("product hero 3D", ["3d", "render", "orbit", "splat"]),
    ("kinetic typography", ["kinetic", "typography", "type", "quote", "lyric", "manifesto", "poem"]),
    ("visual trick or illusion", ["trick", "illusion", "fisheye", "360", "scale jump", "mask", "drop-in", "beat-sync", "beat-scan", "arrow-cue", "world-dive", "dreamscape", "venetian", "teleport", "traffic-light", "magic"]),
    ("cinematic or AI-generated film", ["cinematic", "ai film", "ai-generated", "generated", "film"]),
    ("showreel or montage", ["showreel", "montage", "sizzle", "compilation", "sampler", "homage", "lookbook"]),
    ("offer or announcement", ["offer", "announcement", "hiring", "funding"]),
]

HOOK_FAMILY_LIST = [
    ("question", ["question", "what if"]),
    ("pain", ["pain"]),
    ("bold claim", ["bold", "claim"]),
    ("known brand", ["known brand", "brand"]),
    ("self-proof", ["self-proof", "self proof"]),
    ("pattern break", ["pattern"]),
    ("face to camera", ["face"]),
    ("curiosity gap", ["curiosity"]),
    ("POV", ["pov"]),
    ("challenge", ["challenge"]),
    ("other", ["other"]),
]

TRANSITION_FAMILY_LIST = [
    ("continuous take, no cuts", ["no cuts", "no real cuts", "no hard cuts", "continuous", "one take", "one-take", "single take", "one-shot", "oner"]),
    ("match cut", ["match-cut", "match cut", "shape match", "graphic match", "frame-to-film", "match on", "matched"]),
    ("hard cut or hard switch", ["hard cut", "hard switch", "jump cut", "jump-cut", "straight cut", "smash cut"]),
    ("screen portal or break the frame", ["out of the screen", "out of screen", "jumps out", "steps out", "portal", "break the letterbox", "breaks the letterbox", "into the phone", "swallow", "through the screen", "through the glass", "pull into screen", "pulls into", "out through"]),
    ("morph or transform", ["morph", "transforms", "transformation", "becomes", "turns into", "merge", "shrink", "grows into", "resolve", "resolves", "into wordmark", "to wordmark", "into logo", "to logo", "into the logo", "logo build", "logo builds", "logo mark", "assembles", "colourise", "colorise", "colour burst"]),
    ("zoom-through or push-in", ["zoom", "push-in", "push in", "push into", "push through", "punch in", "punch-in", "dolly", "fly-through", "fly through", "dive", "into the screen", "into monitor", "pull-back", "pull back", "pulls back", "pull out", "pull-out", "scale up until", "fills the frame", "fill screen", "fills screen", "to fill"]),
    ("whip pan", ["whip"]),
    ("speed ramp, freeze or time change", ["speed ramp", "ramp", "slow-mo", "slow motion", "time remap", "sped-up", "sped up", "freeze", "freezes", "time-lapse", "timelapse", "rewind", "reverse", "stop-motion", "scrub"]),
    ("light, colour or exposure change", ["colour wash", "color wash", "wash", "inverse", "invert", "dark-to-white", "white-to-dark", "dark-to-light", "light-to-dark", "white-to-black", "black-to-white", "exposure", "relight", "lights drop", "lights down", "lights-down", "colour change", "colour shift", "background swap", "background change", "gradient", "grade", "colour flip", "night-mode", "black frame", "to black", "to white", "white card", "black card"]),
    ("light flash or leak", ["flash", "light leak", "light-leak", "chromatic", "flare", "white-out", "whiteout", "bloom", "light-streak", "light streak", "glow", "strobe"]),
    ("glitch or pixel break", ["glitch", "datamosh", "rgb split", "pixel", "mosaic", "scan line", "scanline", "crt", "static", "crash", "vhs", "noise"]),
    ("mask or wipe", ["mask", "wipe", "reveal through", "iris", "ink", "splatter", "hourglass", "curtain", "venetian", "blind", "doors", "door", "silhouette", "cut-out reveal", "wipes"]),
    ("object swap or thrown object", ["swap", "swaps", "replace", "content change", "changes inside", "layout change", "throw", "thrown", "prop", "outfit", "costume", "change per", "changes per", "per beat", "each step", "each stride"]),
    ("rotate, flip or spin", ["rotate", "rotation", "spin", "flip", "turns over", "turntable", "tumble", "bend", "curved", "tilt", "3d turn"]),
    ("type-on or text build", ["type-on", "type on", "typed", "typing", "types", "kinetic", "streaming text", "text", "word", "words", "caption", "captions", "title", "letter", "glyph", "numeral", "serif", "type ", "type$", "headline", "lyric", "sentence", "quote", "karaoke", "subtitle", "label"]),
    ("UI state change or cursor action", ["toggle", "pill", "chip", "cursor", "click", "tap", "button", "state change", "notch", "loader", "drop-down", "dropdown", "ui", "screen grab", "highlight", "settings", "counter", "count", "countdown", "digit", "progress", "health bar", "checkbox", "crossed-out", "strike", "peel", "search bar", "notification", "chat bubble", "bubble", "swipe-to", "modal", "menu", "tab", "scroll through"]),
    ("fly-in, drop or float", ["fly", "flies", "flying", "falls", "falling", "fall", "drop", "drops", "rise", "rising", "rises", "float", "floating", "drift", "slam", "slams", "stamp", "pop-in", "pop in", "pops", "card stack", "cards", "overlay", "window pop", "physics", "parallax", "expands", "grow", "grows", "bounce", "scale", "pop", "overshoot", "stack", "builds", "build", "fly-in", "enter", "enters", "lands", "slide-in", "sticker"]),
    ("draw-on or line carry", ["draw-on", "draw on", "drawn", "drawing", "stroke", "line", "lines", "thread", "trace", "branch", "node", "path", "sketch"]),
    ("slide or push", ["slide", "slides", "push", "swipe", "scroll", "carousel"]),
    ("ripple or pulse", ["ripple", "pulse", "shockwave", "ring", "rings", "beat-sync", "on the beat", "on beat"]),
    ("camera move carry-over", ["orbit", "pan", "pans", "panning", "track", "tracking", "handheld", "camera move", "camera", "refocus", "focus", "rack", "macro", "360", "fisheye", "crane", "dolly", "tilt", "lens", "close-up", "wide"]),
    ("split, panel or grid", ["split", "panel", "panels", "grid", "manga", "comic", "frame", "frames", "collage", "thumbnail", "inset", "picture-in-picture", "stacked", "4-up", "bento"]),
    ("particle or burst", ["particle", "particles", "burst", "bursts", "explode", "explodes", "explosion", "shatter", "scatter", "confetti", "spark", "smoke"]),
    ("blur transition", ["blur"]),
    ("cross dissolve or fade", ["dissolve", "fade", "fades", "crossfade", "cross-fade"]),
    ("cut or scene switch", ["cut", "cuts", "switch", "switches", "interlude", "card between", "bookend", "return to", "returns to", "cutaway", "insert", "inserts", "b-roll", "cards between", "chapter", "teleport", "jump to", "back to", "reveal", "reveals"]),
]

TOOL_FAMILY_LIST = [
    ("After Effects", ["after effects"]),
    ("phone camera", ["phone camera"]),
    ("CapCut", ["capcut"]),
    ("Premiere", ["premiere"]),
    ("AI video model", ["ai video"]),
    ("Figma", ["figma"]),
    ("Screen Studio", ["screen studio"]),
    ("AI coding model or code animation", ["ai coding", "html/css", "remotion", "code renderer"]),
    ("Cinema 4D", ["cinema 4d"]),
    ("Blender", ["blender"]),
    ("AI image model", ["ai image"]),
    ("360 camera", ["360"]),
    ("DaVinci Resolve", ["davinci"]),
    ("AI voice or music", ["ai voice", "ai music"]),
    ("other motion tools (Jitter, Rive)", ["jitter", "rive"]),
    ("other design tools", ["photoshop", "illustrator", "procreate"]),
    ("other or unknown", ["unknown", "gaussian"]),
]

ENDING_FAMILY_LIST = [
    ("comment keyword ask", ["comment", "keyword"]),
    ("logo or wordmark", [r"\b(?<!no )logo(?![a-z])", "wordmark", "lockup", r"\b(?<!no )end card", r"\b(?<!no )endcard"]),
    ("URL or button", [r"\b(?<!no )url", r"\.com", "button", r"\b(?<!no )link"]),
    ("no end card", ["none", "no cta", "no end card", "no ending", "no logo", "stare", "cut to black", "abrupt", "just ends", "freeze"]),
    ("tagline or promise card", ["tagline", "promise", "line card", "slogan"]),
]

# Formats in references/formats.md, matched against the raw archetype name.
# A note can match several formats. Counts say how often a construction was
# seen, not how well it worked.
FORMAT_SIGNATURES = {
    1: ("Laptop in a dark room", ["laptop-in-dark-room", "laptop-in-room", "laptop in a dark room", "played on a laptop", "on a laptop", "laptop playback", "wall screen", "played on real laptop"]),
    2: ("Pain, what if, meet X", ["pain", "problem-to-product", "problem, solution", "missed call"]),
    3: ("Logo-first hero film", ["brand film", "brand motion", "glass ui over"]),
    4: ("The video proves itself", ["edited by", "self-prov", "self-demonstrat", "video is the feature", "self-referential"]),
    5: ("Phone held into the lens", ["phone held", "phone filming", "phone-filmed analytics"]),
    6: ("Storyboard vs final", ["storyboard", "painting-to-motion"]),
    7: ("Timeline then final", ["timeline-then-final", "editor timeline then", "keyframe flex", "layer panel", "split-screen process"]),
    8: ("Face hook then film", ["face hook"]),
    9: ("UI fights back", ["ui fights", "escapes the phone"]),
    10: ("Scatter to connected", ["connect", "integration"]),
    11: ("One frame, swapped content", ["one object in many", "restyled", "style changes every beat", "one mockup", "channel-surf"]),
    12: ("In and out claim film", ["chat-to-output", "prompt to app", "prompt to software", "prompt to code", "prompt-to-page", "prompt-to-website", "prompt to website"]),
    13: ("Prompt to scene", ["prompt-to-scene", "prompt-to-image", "prompt card", "single-prompt", "prompt result", "prompt showcase"]),
    14: ("Spend then save flip", ["income-claim", "price caption", "time claim", "cashback", "loss-then-win"]),
    15: ("Split meme reaction", ["meme reaction", "split-screen meme", "split stage", "reacting", "client dm meme"]),
    16: ("Mascot or character explainer", ["mascot", "character explainer", "agent personas", "plush 3d", "employees"]),
    17: ("Hand-made world", ["paper", "pencil", "collage", "plush", "cutout", "felt", "clay"]),
    18: ("Line-race scoreboard", ["scoreboard", "line-race"]),
    19: ("Stacked A/B", ["a/b", "stacked", r"vs ai", "original vs", "original-inset", "side-by-side", "before/after", "model a vs"]),
    20: ("Product hero 3D", ["3d", "render styles", "turnaround", "splat"]),
    21: ("Gadget macro hands demo", ["gadget", "accessory", "unboxing", "hands demo", "hands-only"]),
    22: ("Manifesto with props", ["manifesto", "quote poster", "poem"]),
    23: ("Render progress tease", ["render-progress", "progress"]),
    24: ("Parallel-universe loop", ["parallel-universe"]),
    25: ("Scale-jump loop", ["scale jump", "scale-jump", "scale comparison"]),
    26: ("Teleport montage", ["teleport", "check-in montage", "world tour", "pose montage"]),
    27: ("Customer case study mini documentary", ["case study", "case-study", "mini-documentary"]),
    28: ("First ever history story", ["history", "first ever", "comeback"]),
    29: ("Thrown object swap", ["thrown-object", "throw"]),
    30: ("Output first, then the tutorial", ["tutorial", "then step", "how-to"]),
    31: ("Sound design breakdown", ["sfx breakdown", "sfx timeline", "waveform timeline", "sfx version"]),
    32: ("4-up grid", ["4-up", "multi-panel strip", "four-strip"]),
    33: ("Founder talking head with inserts", ["talking head", "talking-head", "single-take selfie", "story-time", "selfie opinion", "selfie with"]),
    34: ("Offer or announcement", ["offer", "announcement", "hiring"]),
    35: ("POV line over calm footage", ["pov meme", "pov magic"]),
    36: ("Screen as portal", ["escapes the phone", "jumps out of phone", "swallow", "out-of-screen", "portal", "break the letterbox", "jump out of a photo", "teleported into"]),
    37: ("Time-box story", ["elevator", "battery-drain", "time-box"]),
    38: ("Screenshot slot machine", ["gacha", "slot", "screenshot", "follow-the-line", "interactive"]),
    39: ("Document as frame", ["boarding-pass", "receipt", "manual layout", "instant-camera", "spec-sheet"]),
    40: ("Boss-fight health bar", ["boss", "game battle", "game hud", "rhythm-game", "platformer", "whack-a-mole"]),
    41: ("Live self-edit demo", ["edits a video by itself", "edited by", "chat-driven edit", "edit-your-own", "ai editor"]),
    42: ("Double reveal: real or AI", ["real-or-fake", "all along", "not real", "realism test"]),
    43: ("Cheap home stunt vs cinematic", ["real home footage", "budget", "home footage"]),
    44: ("Product as narrator", ["product speaks", "narrator", "first person"]),
    45: ("Familiar app UI as the story device", ["swipe-to-choose", "dating-app", "viewfinder", "map pin", "swipeable", "chat-bubble story", "chat-story"]),
    46: ("Colour brings it to life", ["swatch", "colourise", "silent film into colour", "colour burst", "greyscale"]),
}

CONFIDENCE_WEIGHT = {"high": 1.0, "medium": 1.0, "low": 0.0}  # low notes are excluded by default


def _pattern(k: str) -> "re.Pattern[str]":
    """Start-of-word anchor always; end-of-word anchor too for short keys (4 characters
    or fewer), so "pan" does not match "panel" and "tab" does not match "table"."""
    body = k if k.startswith("\\") or k.endswith("$") else re.escape(k)
    tail = r"(?![a-z])" if len(k) <= 4 and not k.endswith("$") else ""
    return re.compile(r"(?<![a-z0-9])" + body + tail)


def _compile(table):
    return [(name, [_pattern(k) for k in keys]) for name, keys in table]


_ARCH = _compile(ARCHETYPE_FAMILY_LIST)
_HOOK = _compile(HOOK_FAMILY_LIST)
_TRANS = _compile(TRANSITION_FAMILY_LIST)
_TOOL = _compile(TOOL_FAMILY_LIST)
_END = _compile(ENDING_FAMILY_LIST)
_FMT = {n: (name, [_pattern(k) for k in keys]) for n, (name, keys) in FORMAT_SIGNATURES.items()}

# Back-compat dicts (family -> keyword list) for anyone importing the old names.
ARCHETYPE_FAMILIES = dict(ARCHETYPE_FAMILY_LIST)
HOOK_FAMILIES = dict(HOOK_FAMILY_LIST)
TRANSITION_FAMILIES = dict(TRANSITION_FAMILY_LIST)

SOUND_FAMILIES = ["music", "voiceover", "sfx", "mix", "silent"]

RHYTHMS = ["steady", "accelerating", "slow-build", "pulse"]


def sound_family(st: str) -> str:
    """One sound family. A value naming two families ("music + sfx") or saying "mix" is a mix."""
    if st in SOUND_FAMILIES:
        return st
    hits = [k for k in SOUND_FAMILIES if k in st]
    if "mix" in hits or len(hits) > 1:
        return "mix"
    return hits[0] if hits else "unknown"


def lower(x) -> str:
    return x.lower() if isinstance(x, str) else ""


def _match(text: str, compiled) -> list[str]:
    t = lower(text)
    return [name for name, pats in compiled if any(p.search(t) for p in pats)]


def families(text: str, compiled=None) -> list[str]:
    """Every family that matches (multi-label). Falls back to ['unmatched']."""
    if isinstance(compiled, dict):  # old call style: a family -> keywords dict
        compiled = _compile(list(compiled.items()))
    return _match(text, compiled or _ARCH) or ["unmatched"]


def primary(text: str, compiled) -> str:
    """The first family in the fixed list that matches, or 'unmatched'."""
    t = lower(text)
    for name, pats in compiled:
        if any(p.search(t) for p in pats):
            return name
    return "unmatched"


def technique_name(t: str) -> str:
    """Take the NAME part of 'NAME: what it is'. Normalise case and spacing."""
    if not isinstance(t, str):
        return ""
    name = t.split(":", 1)[0].strip()
    name = re.sub(r"\s+", " ", name).strip(" -.").upper()
    return name[:60]


class Stop(Exception):
    """Nothing could be counted: exit 2 and one line that says why."""


OBJECTS = ("hook_0_2s", "sound", "pacing", "typography")
LISTS = ("transitions", "camera_framing", "motion_design", "techniques", "tools_guess", "structure")


def clean(obj: dict) -> list[str]:
    """Take out fields of the wrong type, which would crash the count or be counted letter by letter. Returns their names."""
    wrong = [k for k in OBJECTS if obj.get(k) and not isinstance(obj[k], dict)]
    wrong += [k for k in LISTS if obj.get(k) and not isinstance(obj[k], list)]
    for k in wrong:
        del obj[k]
    if any(not isinstance(b, dict) for b in obj.get("structure") or []):
        obj["structure"] = [b for b in obj["structure"] if isinstance(b, dict)]
        wrong.append("a beat in structure")
    sound = obj.get("sound") or {}
    if sound.get("sfx_used") and not isinstance(sound["sfx_used"], list):
        del sound["sfx_used"]
        wrong.append("sfx_used")
    return wrong


def note_files(paths: list[str]) -> list[pathlib.Path]:
    """Every notes file the inputs name: a file as given, a folder as its *.jsonl files."""
    files: list[pathlib.Path] = []
    for p in paths:
        pp = pathlib.Path(p).expanduser()
        if pp.is_dir():
            files.extend(sorted(pp.glob("*.jsonl")))
        elif pp.is_file():
            files.append(pp)
        else:
            raise Stop(f"{p} does not exist")
    return files


def load(paths: list[str], notes: list[str] | None = None) -> tuple[list[dict], int]:
    """(notes, bad lines). What was left out is added to notes as "file:line: reason"."""
    rows, bad = [], 0
    notes = [] if notes is None else notes
    files = note_files(paths)
    seen = set()
    for f in files:
        raw = f.read_bytes()
        text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig", errors="replace")
        for no, line in enumerate(text.split("\n"), 1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                obj = None
            if not isinstance(obj, dict):
                bad += 1
                notes.append(f"{f.name}:{no}: not a JSON object, line left out")
                continue
            for field in clean(obj):
                notes.append(f"{f.name}:{no}: {field} has the wrong type, field left out")
            key = str(obj.get("id") or "") or json.dumps(obj, sort_keys=True)
            if key in seen:  # the same reel noted twice counts once
                continue
            seen.add(key)
            rows.append(obj)
    return rows, bad


def bucket_duration(d) -> str:
    try:
        d = float(d)
    except (TypeError, ValueError):
        return "unknown"
    for hi, label in [(8, "0-8 s"), (15, "8-15 s"), (25, "15-25 s"), (40, "25-40 s"), (60, "40-60 s"), (90, "60-90 s")]:
        if d < hi:
            return label
    return "90 s+"


def archetype_family(text: str) -> str:
    """Primary archetype family from the fixed list (first match), or 'unmatched'."""
    return primary(text, _ARCH)


def transition_family(text: str) -> str:
    """Primary transition family from the fixed list (first match), or 'unmatched'."""
    return primary(text, _TRANS)


def weight_of(r: dict, include_low: bool) -> float:
    c = lower(r.get("confidence")).strip() or "medium"
    w = CONFIDENCE_WEIGHT.get(c, 1.0)
    if c == "low" and include_low:
        w = 0.5
    return w


def aggregate(rows: list[dict], top: int, include_low: bool = False) -> dict:
    C = collections.Counter
    conf = C(lower(r.get("confidence")).strip() or "blank" for r in rows)
    used = [r for r in rows if weight_of(r, include_low) > 0]
    out: dict = {"notes_total": len(rows), "confidence": conf.most_common(), "reels": len(used),
                 "excluded_low": len(rows) - len(used), "low_weight": 0.5 if include_low else 0.0}
    arch_raw, arch_fam, arch_primary = C(), C(), C()
    hook_type, hook_fam = C(), C()
    trans_primary, trans_multi, trans_unmatched = C(), C(), C()
    cam, motion = C(), C()
    tech, tools, tool_fam, sound_type, rhythm = C(), C(), C(), C(), C()
    aspect, dur_bucket, purpose = C(), C(), C()
    ending, loop_yes = C(), 0.0
    durations, scpt, cuts, wpb = [], [], [], []
    sfx, formats = C(), C()
    arch_techniques: dict[str, C] = collections.defaultdict(C)
    arch_durations: dict[str, list] = collections.defaultdict(list)
    wsum = 0.0

    for r in used:
        w = weight_of(r, include_low)
        wsum += w
        a = lower(r.get("archetype")).strip()
        arch_raw[a] += w
        fams = families(a, _ARCH)
        for f in fams:
            arch_fam[f] += w
        pf = archetype_family(a)
        arch_primary[pf] += w
        for n, (_, pats) in _FMT.items():
            if any(p.search(a) for p in pats):
                formats[n] += w
        h = r.get("hook_0_2s") or {}
        ht = lower(h.get("hook_type")).strip()
        hook_type[ht or "blank"] += w
        hook_fam[primary(ht, _HOOK)] += w
        for t in r.get("transitions") or []:
            pt = transition_family(t)
            trans_primary[pt] += w
            if pt == "unmatched":
                trans_unmatched[lower(t)[:60]] += 1
            for f in families(t, _TRANS):
                trans_multi[f] += w
        for c in r.get("camera_framing") or []:
            cam[lower(c)[:70]] += w
        for m in r.get("motion_design") or []:
            motion[lower(m)[:60]] += w
        for t in r.get("techniques") or []:
            n = technique_name(t)
            if n:
                tech[n] += w
                arch_techniques[pf][n] += w
        seen_tools = set()
        for t in r.get("tools_guess") or []:
            tools[lower(t)] += w
            seen_tools.add(primary(t, _TOOL))
        for tf in seen_tools:
            tool_fam[tf] += w
        s = r.get("sound") or {}
        st = lower(s.get("type")).strip()
        sound_type[sound_family(st)] += w
        for x in s.get("sfx_used") or []:
            sfx[lower(x)[:40]] += w
        p = r.get("pacing") or {}
        rh = re.sub(r"[\s_]+", "-", lower(p.get("rhythm")))
        rhythm[next((k for k in RHYTHMS if k in rh), "other")] += w
        for key, store in (("scene_changes_per_10s", scpt), ("hard_cuts", cuts)):
            try:
                store.append(float(p.get(key)))
            except (TypeError, ValueError):
                pass
        ty = r.get("typography") or {}
        try:
            wpb.append(float(ty.get("words_per_beat")))
        except (TypeError, ValueError):
            pass
        asp = lower(r.get("aspect"))
        aspect["16:9 letterboxed in 9:16" if "letterbox" in asp else ("9:16" if asp.startswith("9:16") else (asp[:12] if asp in ("16:9", "1:1") else "other"))] += w
        dur_bucket[bucket_duration(r.get("duration_s"))] += w
        try:
            d = float(r.get("duration_s"))
            durations.append(d)
            arch_durations[pf].append(d)
        except (TypeError, ValueError):
            pass
        for b in r.get("structure") or []:
            purpose[lower(b.get("purpose")) or "blank"] += w
        e = lower(r.get("ending_cta"))
        ends = _match(e, _END) or ["other (a final shot or line, no card)"]
        for k in ends:
            ending[k] += w
        lp = lower(r.get("loop")).strip()
        if lp and not lp.startswith(("no", "weak")) and not re.search(r"\bnot\b", lp[:12]):
            loop_yes += w

    def stats(v):
        if not v:
            return {}
        return {"n": len(v), "min": min(v), "median": statistics.median(v), "mean": round(statistics.mean(v), 2), "max": max(v)}

    def mc(c, n=None):
        return [(k, round(v, 2)) for k, v in c.most_common(n)]

    uses = sum(trans_primary.values())
    tt = uses or 1
    out.update({
        "weighted_notes": round(wsum, 2),
        "archetype_primary_family": mc(arch_primary),
        "archetype_families": mc(arch_fam),
        "archetype_unmatched_share": round(arch_primary.get("unmatched", 0) / (wsum or 1), 4),
        "archetype_raw_distinct": len(arch_raw),
        "archetype_raw_top": mc(arch_raw, top * 3),
        "format_counts": {n: [FORMAT_SIGNATURES[n][0], round(formats.get(n, 0), 2)] for n in sorted(FORMAT_SIGNATURES)},
        "hook_type_raw": mc(hook_type),
        "hook_families": mc(hook_fam),
        "transition_primary_family": mc(trans_primary),
        "transition_families": mc(trans_multi),
        "transition_uses": round(uses, 2),
        "transition_unmatched_share": round(trans_primary.get("unmatched", 0) / tt, 4),
        "transition_unmatched_examples": trans_unmatched.most_common(top),
        "camera_top": mc(cam, top),
        "motion_top": mc(motion, top),
        "techniques_distinct": len(tech),
        "techniques_top": mc(tech, top * 2),
        "tools": mc(tools),
        "tool_families": mc(tool_fam),
        "sound_type": mc(sound_type),
        "sfx_top": mc(sfx, top),
        "rhythm": mc(rhythm),
        "aspect": mc(aspect),
        "duration_buckets": mc(dur_bucket),
        "duration_stats": stats(durations),
        "scene_changes_per_10s": stats(scpt),
        "hard_cuts": stats(cuts),
        "words_per_beat": stats(wpb),
        "beat_purposes": mc(purpose),
        "ending_families": mc(ending),
        "loops_back": round(loop_yes, 2),
        "techniques_by_archetype_family": {k: mc(v, 8) for k, v in sorted(arch_techniques.items())},
        "median_duration_by_archetype_family": {k: statistics.median(v) for k, v in sorted(arch_durations.items()) if v},
    })
    return out


def to_markdown(a: dict) -> str:
    L = [f"# Aggregate of {a['reels']} reel notes", ""]
    L.append(f"Notes read: {a['notes_total']}. Confidence: " + ", ".join(f"{k} {v}" for k, v in a["confidence"]) + ".")
    L.append(f"Low-confidence notes excluded: {a['excluded_low']} (pass --include-low to count them at weight {0.5}).")
    L.append("")
    W = a["weighted_notes"] or 1

    def table(title, pairs, total=None):
        L.append(f"## {title}")
        L.append("")
        L.append("| Value | Count | Share |")
        L.append("|---|---|---|")
        tot = total or W
        for k, v in pairs:
            L.append(f"| {k} | {v:g} | {round(100 * v / tot)}% |")
        L.append("")

    table("Archetype primary family (first match in the fixed list, adds to 100%)", a["archetype_primary_family"])
    L.append(f"Archetype unmatched share: {round(100 * a['archetype_unmatched_share'], 1)}%")
    L.append("")
    table("Archetype families (multi-label, a note can sit in more than one)", a["archetype_families"])
    L.append(f"Distinct raw archetype names: {a['archetype_raw_distinct']}")
    L.append("")
    L.append("## Format counts (notes whose archetype matches the format signature)")
    L.append("")
    L.append("| # | Format | Notes |")
    L.append("|---|---|---|")
    for n, (name, c) in a["format_counts"].items():
        L.append(f"| {n} | {name} | {c:g} |")
    L.append("")
    table("Hook families", a["hook_families"])
    tu = a["transition_uses"] or 1
    table("Transition primary family (count of uses, adds to 100%)", a["transition_primary_family"], total=tu)
    L.append(f"Transition unmatched share: {round(100 * a['transition_unmatched_share'], 1)}% of {tu:g} uses")
    L.append("")
    table("Sound type", a["sound_type"])
    table("Pacing rhythm", a["rhythm"])
    table("Aspect", a["aspect"])
    table("Duration buckets", a["duration_buckets"])
    for k in ["duration_stats", "scene_changes_per_10s", "hard_cuts", "words_per_beat"]:
        L.append(f"- {k}: {a[k]}")
    L.append(f"- loops back to the first frame: {a['loops_back']:g} of {W:g}")
    L.append("")
    table("Beat purposes (count of beats)", a["beat_purposes"], total=sum(v for _, v in a["beat_purposes"]))
    table("Endings (a note can have more than one)", a["ending_families"])
    table("Tool families (guessed from the frames, not confirmed; share of notes)", a["tool_families"])
    table("Camera and framing (top)", a["camera_top"])
    table("Motion design (top)", a["motion_top"])
    table("SFX (top)", a["sfx_top"])
    L.append(f"Distinct technique names: {a['techniques_distinct']}")
    L.append("")
    table("Techniques (top)", a["techniques_top"])
    L.append("## Top techniques per archetype primary family")
    L.append("")
    for fam, pairs in a["techniques_by_archetype_family"].items():
        L.append(f"- **{fam}** (median {a['median_duration_by_archetype_family'].get(fam, '?')} s): " + "; ".join(f"{n} ({c:g})" for n, c in pairs))
    L.append("")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+", help="JSONL files or folders of *.jsonl")
    ap.add_argument("--out", help="write the Markdown report here (default: stdout)")
    ap.add_argument("--json", help="also write raw counts as JSON here")
    ap.add_argument("--top", type=int, default=40)
    ap.add_argument("--include-low", action="store_true", help="count low-confidence notes at half weight instead of excluding them")
    args = ap.parse_args()
    left_out: list[str] = []
    try:
        for out in filter(None, (args.out, args.json)):
            if pathlib.Path(out).exists() and any(pathlib.Path(out).samefile(f) for f in note_files(args.inputs)):
                raise Stop(f"{out} is one of the inputs: choose another file")
        rows, bad = load(args.inputs, left_out)
        for line in left_out:
            print(line, file=sys.stderr)
        if not rows:
            raise Stop("no notes found")
        agg = aggregate(rows, args.top, include_low=args.include_low)
        if not agg["reels"]:
            raise Stop(f"all {len(rows)} notes are low confidence (count them with --include-low)")
    except (Stop, OSError) as e:
        print(f"aggregate_notes: nothing was counted: {e}", file=sys.stderr)
        return 2
    agg["bad_lines"] = bad
    md = to_markdown(agg)
    if args.out:
        pathlib.Path(args.out).write_text(md, encoding="utf-8")
    else:
        print(md)
    if args.json:
        pathlib.Path(args.json).write_text(json.dumps(agg, indent=1), encoding="utf-8")
    print(f"aggregated {agg['reels']} of {agg['notes_total']} notes ({agg['excluded_low']} low-confidence excluded, {bad} bad lines skipped); "
          f"transition unmatched {round(100 * agg['transition_unmatched_share'], 1)}%, archetype unmatched {round(100 * agg['archetype_unmatched_share'], 1)}%",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
