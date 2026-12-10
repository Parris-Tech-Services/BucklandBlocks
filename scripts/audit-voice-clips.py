#!/usr/bin/env python3
"""Read-only audit of the 20 approved Buckland voice clips (TASK-00152/153/157).

Prints the ID -> speaker -> trigger -> caption length -> SHA-256 check -> duration -> loudness -> peak
matrix and flags duplicates, hash mismatches, clipping, long pauses and loudness outliers.
Needs ffmpeg and ffprobe. Makes no network calls and changes no files.
Run from the repository root: python3 scripts/audit-voice-clips.py
"""
import collections, hashlib, json, re, statistics, subprocess, sys

clips = json.load(open("audio/buckland-voice-manifest.json"))["clips"]
rows, flags = [], []
for c in clips:
    f = c["file"]
    data = open(f, "rb").read()
    sha_ok = hashlib.sha256(data).hexdigest() == c["sha256"] and len(data) == c["bytes"]
    dur = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())
    log = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af",
         "ebur128=peak=true,silencedetect=n=-45dB:d=0.4", "-f", "null", "-"],
        capture_output=True, text=True).stderr
    lufs = float(re.findall(r"\n\s+I:\s+(-?[\d.]+) LUFS", log)[-1])
    peak = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])
    pauses = [float(x) for x in re.findall(r"silence_duration: ([\d.]+)", log)]
    rows.append((c["id"], c["speaker"], c["voiceName"], c["trigger"], len(c["text"].split()), sha_ok, dur, lufs, peak, pauses))
    if not sha_ok: flags.append(f"{c['id']}: file differs from manifest hash/size")
    if peak > -1.0: flags.append(f"{c['id']}: peak {peak} dBFS (clipping risk)")
    if pauses: flags.append(f"{c['id']}: pause(s) of {pauses} s")

for key in ("sha256", "text", "file"):
    for v, n in collections.Counter(c[key] for c in clips).items():
        if n > 1: flags.append(f"duplicate {key}: {v[:40]}")
mean = statistics.mean(r[7] for r in rows)
for r in rows:
    if abs(r[7] - mean) > 3: flags.append(f"{r[0]}: {r[7]} LUFS is {r[7]-mean:+.1f} LU from the set mean {mean:.1f}")

print("id | speaker | voice | trigger | words | sha ok | sec | LUFS | peak dBFS")
for r in rows:
    print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]:.1f} | {r[7]} | {r[8]}")
print(f"\nloudness range {min(r[7] for r in rows)} to {max(r[7] for r in rows)} LUFS (mean {mean:.1f})")
print("FLAGS:" if flags else "No flags.")
for f in flags: print(" -", f)
sys.exit(1 if any("differs" in f or "duplicate" in f for f in flags) else 0)
