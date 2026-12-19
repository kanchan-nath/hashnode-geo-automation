---
name: humanizer-anti-slop
description: Strips AI fingerprints (em-dashes, invisible Unicode watermarks, AI slop lexicon, antithesis cliches) and scores burstiness, specificity, slop density, fingerprint, and voice using humanize.py and detect.py.
---

# Humanizer & Anti-Slop Skill (Long-Form Hashnode Edition)

Deterministic humanizer tools live right inside this folder:
- `humanize.py`
- `detect.py`
- `slop.json`

## Commands
```bash
python3 skills/humanizer-anti-slop/humanize.py posts/<slug>.md -o posts/<slug>.md --report
python3 skills/humanizer-anti-slop/detect.py posts/<slug>.md
```

## Five-Check Target (Verdict = `PASS`)
- Overall score `>= 70`, with **no individual check below `55`**:
  1. `BURSTINESS`: Mix short 5-word punch lines with 15–22 word technical explanations.
  2. `SPECIFICITY`: Keep concrete numbers, exact status codes, file paths, limits, and tool names.
  3. `SLOP DENSITY`: Zero banned AI words (`delve`, `leverage`, `robust`, `seamless`, `tapestry`, `game-changer`, `unlock`, `supercharge`, `moreover`, `furthermore`).
  4. `FINGERPRINT`: Zero em-dashes (`—`), curly quotes, or invisible Unicode characters.
  5. `VOICE`: Use natural contractions (`don't`, `won't`, `that's`, `it's`), first-person `"I"`/`"you"`, and zero `"It's not just X, it's Y"` antithesis clichés or `"Thoughts?"` endings.

## Honest Disclosure
These 5 checks are deterministic local heuristics measuring signals common in AI writing. Fix any flagged structural line manually and re-run `detect.py` until it prints `PASS`.
