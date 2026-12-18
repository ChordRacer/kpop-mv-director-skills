#!/usr/bin/env python3
"""
kpop-mv-director-skills validator (v0.2)

Checks a song-input.yaml (and the preset it points to) before you spend credits.

Usage:
    python tools/validate.py templates/song-input.yaml
    python tools/validate.py --presets            # check every preset in presets/

Requires: PyYAML  (pip install pyyaml)
Optional: jsonschema (pip install jsonschema) for full schema checks.

Exit code 0 = no errors (warnings allowed), 1 = errors found.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required: pip install pyyaml")

try:
    import jsonschema  # type: ignore
except ImportError:  # pragma: no cover
    jsonschema = None

ROOT = Path(__file__).resolve().parent.parent
PRESET_DIR = ROOT / "presets"
SCHEMA_DIR = ROOT / "schemas"

# Per-request limits: (images, videos, audio, min_sec, max_sec)
ENGINE_LIMITS = {
    "seedance-2.5": (30, 10, 10, 4, 30),
}

RIGS = {"bolt_cinebot", "technocrane", "fpv_drone", "steadicam", "gimbal", "handheld",
        "dolly", "overhead_crane", "tracking_vehicle", "static"}
TAGS = {"LIP-SYNC", "RAP", "GROUP DANCE", "KILLING PART", "BEAT DROP", "STORY",
        "BAND PERFORMANCE", "INSTRUMENTAL"}
VOCAL_TAGS = {"LIP-SYNC", "RAP"}
ALL_MEMBERS = "@all"  # lyric ref: every member sings the line
BANNED_OUTPUT_WORDS = ["hyperrealistic", "photorealistic", "8k", "masterpiece", "unreal engine",
                       "octane", "flawless skin", "perfect lighting", "film still", "cinema still"]
MAX_IDENTITY_LOCKS = 5
IMAGE_MODELS = {"soul_cinematic", "nano_banana_3", "gpt_image_2_6"}
DEVICE_WORDS = ["grinder", "smoke machine", "fog machine", "fogger", "rain bar", "rain tower", "wind machine", "leaf blower"]
OVERLAY_WORDS = ["film burn", "light leak", "film frame", "frame border", "sprocket", "letterbox", "black bars"]

LINE_RE = re.compile(r"^\[(\d{1,2}):(\d{2})\]\s*(.*)$")
TAG_RE = re.compile(r"\[([A-Z][A-Z \-]+)\]")
REFS_RE = re.compile(r"\(([^()]*@[^()]*)\)\s*$")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.infos: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def info(self, msg: str) -> None:
        self.infos.append(msg)

    def print(self) -> None:
        for label, items in (("ERROR", self.errors), ("WARN ", self.warnings), ("INFO ", self.infos)):
            for m in items:
                print(f"  [{label}] {m}")
        print(f"\n  {len(self.errors)} error(s), {len(self.warnings)} warning(s), {len(self.infos)} info")


def mmss(s: str) -> int:
    m, sec = s.strip().split(":")
    return int(m) * 60 + int(sec)


def fmt(t: float) -> str:
    return f"{int(t // 60):02d}:{int(t % 60):02d}"


def schema_check(data, schema_name: str, rep: Report, label: str) -> None:
    if jsonschema is None:
        rep.info(f"{label}: jsonschema not installed, skipped full schema check (pip install jsonschema)")
        return
    schema = json.loads((SCHEMA_DIR / schema_name).read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)
    for err in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
        path = "/".join(str(p) for p in err.path) or "(root)"
        rep.error(f"{label} schema: {path}: {err.message}")


# --------------------------------------------------------------------------- presets

def check_preset(path: Path, rep: Report, for_song: bool = False) -> dict | None:
    label = f"preset {path.name}"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        rep.error(f"{label}: invalid JSON: {e}")
        return None
    schema_check(data, "preset.schema.json", rep, label)

    if data.get("preset_id") and data["preset_id"] != path.stem:
        rep.error(f"{label}: preset_id '{data['preset_id']}' does not match file name '{path.stem}'")

    for rig in data.get("recommended_rigs", []):
        if rig not in RIGS:
            rep.error(f"{label}: unknown rig '{rig}'")
    kp = data.get("killing_part_treatment", {})
    if kp.get("rig") and kp["rig"] not in RIGS:
        rep.error(f"{label}: killing_part_treatment.rig '{kp['rig']}' is not a rig ID")

    # Text that goes straight into prompts must be clean.
    prompt_text = " ".join(str(data.get(k, "")) for k in ("look_lock", "default_set", "beat_drop_treatment"))
    prompt_text += " " + " ".join(data.get("practical_sfx", []))
    prompt_text += " " + str(kp.get("description", ""))
    low = prompt_text.lower()
    for w in BANNED_OUTPUT_WORDS:
        if w in low:
            rep.error(f"{label}: banned word '{w}' in prompt-facing text")
    for w in data.get("avoid_in_prompt", []):
        if re.search(rf"\b{re.escape(w.lower())}\b", low):
            rep.error(f"{label}: '{w}' is in avoid_in_prompt but appears in prompt-facing text")
    if re.search(r"#[0-9a-f]{6}", low):
        rep.error(f"{label}: hex color in prompt-facing text (use color_words)")
    if re.search(r"\b\d{2,3}\s?fps\b", low):
        rep.warn(f"{label}: frame-rate number in prompt-facing text; describe slow motion visually")

    effect_text = " ".join(data.get("practical_sfx", []) + data.get("insert_ideas", [])).lower()
    for w in DEVICE_WORDS:
        if re.search(rf"\b{re.escape(w)}s?\b", effect_text):
            rep.warn(f"{label}: '{w}' named in practical_sfx/insert_ideas; engines draw named devices into the shot (describe the effect and its direction)")
    if not data.get("insert_ideas"):
        rep.warn(f"{label}: no insert_ideas; the builder needs concept inserts (symbolic props, situations) for every block")
    for w in data.get("avoid_in_prompt", []):
        if re.search(rf"\b{re.escape(w.lower())}\b", " ".join(data.get("insert_ideas", [])).lower()):
            rep.error(f"{label}: '{w}' is in avoid_in_prompt but appears in insert_ideas")

    setup = str(data.get("lighting_and_color", {}).get("setup", "")).lower()
    if "backlight" in setup and "key" not in setup:
        rep.warn(f"{label}: lighting setup is backlight-only; add a front or three-quarter key so faces stay readable")

    if re.search(r"\bframes?\b", str(data.get("look_lock", "")).lower()):
        rep.warn(f"{label}: look_lock uses the word 'frame'; engines may draw a film-frame border (write 'image' or 'picture')")

    ig = data.get("image_generation")
    if ig is None:
        rep.warn(f"{label}: no image_generation block (recommended model + example_prompt)")
    else:
        if ig.get("recommended_model") not in IMAGE_MODELS:
            rep.error(f"{label}: image_generation.recommended_model must be one of {sorted(IMAGE_MODELS)}")
        ex = str(ig.get("example_prompt", "")).lower()
        for w in OVERLAY_WORDS + [w.lower() for w in data.get("avoid_in_prompt", [])]:
            if re.search(rf"\b{re.escape(w)}\b", ex):
                rep.error(f"{label}: example_prompt contains '{w}'")
        if re.search(r"#[0-9a-f]{6}", ex):
            rep.error(f"{label}: example_prompt contains a hex color")
        if "edge to edge" not in ex and not for_song:
            rep.info(f"{label}: example_prompt does not close with 'The scene fills the whole picture edge to edge.'")

    gen_ar = data.get("framing", {}).get("generation_aspect_ratio")
    look = data.get("look_lock", "")
    if gen_ar and not look.startswith(gen_ar):
        rep.warn(f"{label}: look_lock should start with the generation aspect ratio '{gen_ar}'")
    return data


# --------------------------------------------------------------------------- song input

def collect_refs(refs: dict, rep: Report) -> dict:
    """Return {id: {"kind": image|video|audio, "count": n, "category": str, "obj": dict}}."""
    table: dict[str, dict] = {}

    def add(rid, kind, count, category, obj):
        if rid in table:
            rep.error(f"duplicate reference id {rid}")
        table[rid] = {"kind": kind, "count": count, "category": category, "obj": obj}

    for category, items in (refs.get("images") or {}).items():
        for it in items or []:
            add(it.get("id"), "image", len(it.get("files") or []), category, it)
    for category, items in (refs.get("videos") or {}).items():
        for it in items or []:
            add(it.get("id"), "video", 1, category, it)
    for it in refs.get("audio") or []:
        add(it.get("id"), "audio", 1, "audio", it)
    return table


def parse_lyrics(text: str):
    out = []
    for raw in (text or "").splitlines():
        line = raw.strip()
        if not line:
            continue
        m = LINE_RE.match(line)
        if not m:
            out.append({"raw": line, "time": None, "tags": [], "refs": [], "lyric": line})
            continue
        t = int(m.group(1)) * 60 + int(m.group(2))
        body = m.group(3)
        refs = []
        rm = REFS_RE.search(body)
        if rm:
            refs = [r.strip() for r in rm.group(1).split(",") if r.strip()]
            body = body[: rm.start()]
        tags = TAG_RE.findall(body)
        lyric = TAG_RE.sub("", body).strip()
        out.append({"raw": line, "time": t, "tags": tags, "refs": refs, "lyric": lyric})
    return out


def check_song(path: Path, rep: Report) -> None:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    schema_check(data, "song-input.schema.json", rep, path.name)

    ti = data.get("track_info", {}) or {}
    ps = data.get("production_specs", {}) or {}
    refs = data.get("references", {}) or {}
    timeline = data.get("timeline", []) or []

    # Preset
    preset_id = ti.get("concept_preset")
    preset = None
    ppath = PRESET_DIR / f"{preset_id}.json"
    if not ppath.exists():
        rep.error(f"concept_preset '{preset_id}' not found in presets/")
    else:
        preset = check_preset(ppath, rep, for_song=True)
        if preset and ti.get("genre", {}).get("primary") not in preset.get("recommended_genres", []):
            rep.info(f"genre '{ti.get('genre', {}).get('primary')}' is not in {preset_id}'s recommended_genres (allowed, just unusual)")

    table = collect_refs(refs, rep)
    characters = [r for r in table.values() if r["category"] == "characters"]

    # Track-level checks
    if ti.get("member_count") is not None and ti["member_count"] != len(characters):
        rep.warn(f"member_count is {ti['member_count']} but {len(characters)} character references exist")
    for c in characters:
        if c["obj"].get("likeness") not in ("original_character", "consented_performer"):
            rep.warn(f"{c['obj'].get('id')}: set likeness to original_character or consented_performer")
    if ti.get("artist_type") == "Co-ed" or ti.get("gender") == "Co-ed":
        for c in characters:
            if not c["obj"].get("gender"):
                rep.warn(f"{c['obj'].get('id')}: Co-ed group needs per-member gender")
    for r in table.values():
        if r["kind"] == "video" and r["obj"].get("use") not in ("choreography_only", "camera_only", "motion_and_subject"):
            rep.warn(f"{r['obj'].get('id')}: video reference needs use: choreography_only | camera_only | motion_and_subject")
    if ps.get("image_model") is not None and ps.get("image_model") not in IMAGE_MODELS:
        rep.error(f"production_specs.image_model must be one of {sorted(IMAGE_MODELS)}")
    if ps.get("generation_resolution") in ("4K", "2K"):
        rep.error("generation_resolution must be 480p/720p/1080p; put 4K in delivery_resolution")

    target = ti.get("target_model", "seedance-2.5")
    limits = ENGINE_LIMITS.get(target)
    bpm = ti.get("bpm")
    bar = 240 / bpm if bpm else None
    song_len = mmss(ti["duration"]) if ti.get("duration") else None

    prev_end = None
    for blk in timeline:
        bid = blk.get("block_id", "?")
        try:
            start_s, end_s = (mmss(x) for x in blk["time"].split("-"))
        except Exception:
            rep.error(f"{bid}: cannot parse time '{blk.get('time')}' (use 'MM:SS - MM:SS')")
            continue
        length = end_s - start_s
        if length <= 0:
            rep.error(f"{bid}: end time must be after start time")
            continue
        if limits:
            if length < limits[3] or length > limits[4]:
                rep.error(f"{bid}: {length}s block is outside {target}'s {limits[3]}-{limits[4]}s range")
        if prev_end is not None and start_s != prev_end:
            kind = "gap" if start_s > prev_end else "overlap"
            rep.warn(f"{bid}: {kind} between {fmt(prev_end)} and {fmt(start_s)}")
        prev_end = end_s
        if song_len and end_s > song_len:
            rep.error(f"{bid}: ends after the song duration {ti['duration']}")
        if bar:
            bars = length / bar
            if abs(bars - round(bars)) > 0.15:
                rep.info(f"{bid}: {length}s = {bars:.1f} bars at {bpm} BPM; real song sections usually land on whole bars")

        # Rigs
        rigs = blk.get("camera_rig", {}) or {}
        for slot, val in rigs.items():
            if slot not in ("primary", "secondary", "accent"):
                rep.error(f"{bid}: camera_rig.{slot} is not a valid slot (primary | secondary | accent)")
                continue
            rig = val.get("rig") if isinstance(val, dict) else val
            if rig not in RIGS:
                rep.error(f"{bid}: camera_rig.{slot} '{rig}' is not a rig ID ({', '.join(sorted(RIGS))})")

        # References
        active = list(blk.get("active_refs") or [])
        audio_ref = blk.get("audio_ref")
        for rid in active + ([audio_ref] if audio_ref else []):
            if rid not in table:
                rep.error(f"{bid}: unknown reference {rid}")
        if audio_ref and audio_ref in table and table[audio_ref]["kind"] != "audio":
            rep.error(f"{bid}: audio_ref {audio_ref} is not an audio reference")
        n_img = sum(table[r]["count"] for r in active if r in table and table[r]["kind"] == "image")
        n_vid = sum(1 for r in active if r in table and table[r]["kind"] == "video")
        audio_ids = {r for r in active if r in table and table[r]["kind"] == "audio"}
        if audio_ref:
            audio_ids.add(audio_ref)
        n_aud = len(audio_ids)
        if limits:
            for name, n, lim in (("images", n_img, limits[0]), ("videos", n_vid, limits[1]), ("audio", n_aud, limits[2])):
                if n > lim:
                    rep.error(f"{bid}: {n} {name} exceed {target}'s per-request limit of {lim}")
        rep.info(f"{bid}: per-request load {n_img} images / {n_vid} videos / {n_aud} audio")

        if audio_ref in table:
            dur = table[audio_ref]["obj"].get("duration_sec")
            if dur is not None and abs(dur - length) > 0.5:
                rep.warn(f"{bid}: audio {audio_ref} is {dur}s but the block is {length}s")

        locked = [r for r in active if r in table and table[r]["category"] == "characters"]
        if len(locked) > MAX_IDENTITY_LOCKS:
            focus = blk.get("focus_members") or []
            msg = f"{bid}: {len(locked)} identity-locked characters (>5 reduces stability)"
            if focus:
                rep.warn(msg + f"; builder will keep close-ups on focus_members {focus}")
            else:
                rep.warn(msg + "; add focus_members")
        for f in blk.get("focus_members") or []:
            if f not in locked:
                rep.error(f"{bid}: focus_member {f} is not an active character")

        sets = [r for r in active if r in table and table[r]["category"] == "sets_and_locations"]
        if len(sets) > 1:
            unrelated = [s for s in sets if not table[s]["obj"].get("spatial_relation")]
            if len(unrelated) == len(sets):
                rep.warn(f"{bid}: {len(sets)} sets active but none has spatial_relation; the engine may blend them into one hybrid set")

        # Cut plan: can the shot count fit the block?
        brh = blk.get("generation_rhythm") or {}
        prh = (preset or {}).get("generation_rhythm", {})
        lo_rh = (data.get("look_overrides") or {}).get("generation_rhythm") or {}
        min_sec = brh.get("min_shot_sec", lo_rh.get("min_shot_sec", prh.get("min_shot_sec")))
        if brh.get("shots"):
            lo_n = int(str(brh["shots"]).split("-")[0])
            src = "generation_rhythm.shots"
        elif lo_rh.get("shots_per_24s") or prh.get("shots_per_24s"):
            per24 = str(lo_rh.get("shots_per_24s") or prh.get("shots_per_24s"))
            lo_n = max(1, round(int(per24.split("-")[0]) * length / 24))
            src = "shots_per_24s scaled to the block"
        else:
            lo_n = None
        if lo_n and min_sec and lo_n * float(min_sec) > length:
            rep.warn(f"{bid}: {lo_n} shots x {min_sec}s minimum = {lo_n * float(min_sec):.1f}s does not fit {length}s ({src}); "
                     f"lower the shot count or min_shot_sec")

        # Inserts and one-takes
        for ins in blk.get("inserts") or []:
            for w in DEVICE_WORDS:
                if re.search(rf"\b{re.escape(w)}s?\b", str(ins).lower()):
                    rep.warn(f"{bid}: insert names a device ('{w}'); describe the effect, not the machine")
        if blk.get("long_take"):
            rep.info(f"{bid}: long_take is on; the builder may hold one shot longer than 2 bars")

        # Lyrics
        lines = parse_lyrics(blk.get("lyrics", ""))
        any_group = False
        for ln in lines:
            if ln["time"] is None:
                rep.warn(f"{bid}: lyric line without [MM:SS] timestamp: '{ln['raw'][:40]}'")
                continue
            if not (start_s <= ln["time"] < end_s):
                rep.error(f"{bid}: lyric at {fmt(ln['time'])} is outside the block {blk['time']}")
            for tag in ln["tags"]:
                if tag not in TAGS:
                    rep.error(f"{bid}: unknown tag [{tag}] at {fmt(ln['time'])}")
            for r in ln["refs"]:
                if r == ALL_MEMBERS:
                    continue
                if r not in active:
                    rep.warn(f"{bid}: {r} used in lyrics at {fmt(ln['time'])} but missing from active_refs")
            if "GROUP DANCE" in ln["tags"]:
                any_group = True
            sung_kp = "KILLING PART" in ln["tags"] and ln["lyric"] and not ln["lyric"].startswith("(")
            if VOCAL_TAGS & set(ln["tags"]) or sung_kp:
                singers = [r for r in ln["refs"] if r == ALL_MEMBERS
                           or (r in table and table[r]["category"] == "characters")]
                if not singers:
                    focus = (blk.get("focus_members") or [None])[0]
                    fallback = f"builder will use focus member {focus}" if focus else "nobody is set to sing it"
                    rep.warn(f"{bid}: lip-sync line at {fmt(ln['time'])} names no singer; {fallback}. "
                             f"Add (@member_N) or ({ALL_MEMBERS})")
            if "KILLING PART" in ln["tags"] and ln["lyric"] and not ln["lyric"].startswith("("):
                ramp = preset and preset.get("killing_part_treatment", {}).get("speed_ramp")
                if ramp:
                    rep.info(f"{bid}: killing part at {fmt(ln['time'])} has vocals and a speed ramp; builder will split it into a real-time vocal shot + slow-motion gesture shot")
            if "BAND PERFORMANCE" in ln["tags"] and ti.get("artist_type") != "Band":
                rep.info(f"{bid}: [BAND PERFORMANCE] used but artist_type is {ti.get('artist_type')}")
        if any_group and ti.get("artist_type") in ("Solo", "Duo") and not ti.get("backup_dancers"):
            rep.warn(f"{bid}: [GROUP DANCE] with a {ti.get('artist_type')} artist and backup_dancers = 0")

    if song_len and prev_end is not None and prev_end < song_len:
        rep.info(f"timeline covers {fmt(prev_end)} of {ti['duration']}; add blocks for the rest when ready")


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate kpop-mv-director-skills inputs")
    ap.add_argument("yaml", nargs="?", help="path to song-input.yaml")
    ap.add_argument("--presets", action="store_true", help="validate every preset in presets/")
    args = ap.parse_args()
    try:  # Windows consoles: never crash on Korean lyrics or other non-ASCII text
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    if not args.yaml and not args.presets:
        ap.print_help()
        return 1

    failed = False
    if args.presets:
        for p in sorted(PRESET_DIR.glob("*.json")):
            if p.name.startswith("_"):
                continue
            rep = Report()
            print(f"\n== {p.relative_to(ROOT)}")
            check_preset(p, rep)
            rep.print()
            failed |= bool(rep.errors)
    if args.yaml:
        rep = Report()
        path = Path(args.yaml)
        print(f"\n== {path}")
        check_song(path, rep)
        rep.print()
        failed |= bool(rep.errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
