# Voice clip audit (TASK-00152 / TASK-00157)

Automated, read-only check of the 20 approved Buckland Blocks recordings (VO061-VO080) listed in
`audio/buckland-voice-manifest.json`. Reproduce with `python3 scripts/audit-voice-clips.py` (needs ffmpeg).
No clip was changed, regenerated or re-encoded, and no network or paid API was used.

## Result

- **Integrity:** all 20 files match the manifest SHA-256 and byte size. No duplicate IDs, files, hashes or captions.
- **Speaker:** one voice (Andy Black, "Field guide") for every clip, so no speaker changes in this set.
- **Clipping:** none. The loudest peak is -4.6 dBFS (VO071).
- **Pauses:** no silence of 0.4 s or longer (below -45 dB) inside any clip.
- **Loudness:** -29.7 to -24.5 LUFS (mean -27.2), a 5.2 LU spread. All clips are quiet by streaming standards
  (about -16 LUFS), so they will sit low against game sound. VO068 (-29.7) and VO075 (-29.2) are the quietest.

## Matrix

| ID | Trigger | Words | Seconds | LUFS | Peak dBFS |
|---|---|---|---|---|---|
| VO061 | First launch | 21 | 6.2 | -25.9 | -8.5 |
| VO062 | First block picked up | 20 | 5.1 | -26.1 | -8.7 |
| VO063 | First tool selected | 14 | 3.6 | -27.9 | -12.4 |
| VO064 | Crafting tutorial | 16 | 5.4 | -25.8 | -7.0 |
| VO065 | Dusk approaches | 14 | 4.1 | -27.8 | -9.4 |
| VO066 | Health reduced | 13 | 4.6 | -26.8 | -10.0 |
| VO067 | Health critical | 14 | 4.7 | -26.9 | -7.7 |
| VO068 | Save complete | 10 | 3.2 | -29.7 | -12.2 |
| VO069 | Save not confirmed | 13 | 3.8 | -26.7 | -8.8 |
| VO070 | First mined material | 15 | 4.9 | -26.3 | -7.3 |
| VO071 | Craft first item | 14 | 5.3 | -24.5 | -4.6 |
| VO072 | Inventory full | 12 | 3.5 | -26.6 | -9.6 |
| VO073 | Tool durability warning proposed | 17 | 5.0 | -27.0 | -9.2 |
| VO074 | Approach high ledge | 12 | 3.1 | -27.4 | -12.1 |
| VO075 | Fall damage | 13 | 3.6 | -29.2 | -11.6 |
| VO076 | First furnace use proposed | 17 | 5.3 | -28.3 | -8.8 |
| VO077 | Return to camp | 14 | 4.3 | -27.5 | -8.2 |
| VO078 | Respawn | 15 | 3.9 | -27.2 | -10.0 |
| VO079 | Session complete | 19 | 5.3 | -28.7 | -12.1 |
| VO080 | Voice off setting | 14 | 3.9 | -27.2 | -9.6 |

## What this does not show

- Pronunciation, pacing and whether each clip sounds right need a human listen; this audit cannot judge them.
- Leading and trailing silence was checked only for pauses of 0.4 s or more, not measured exactly.
- Playback in the real game mix (TASK-00155) is untested.
- Loudness normalisation (TASK-00154) was **not** applied. It needs a before/after hash plan and your approval,
  because the manifest hashes are checked at build time by `scripts/prepare-voice-clips.mjs`.
