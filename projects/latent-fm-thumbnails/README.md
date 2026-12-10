# LATENT FM — YouTube Thumbnail Template (1280×720)

## How to make a thumbnail
1. Add an episode to `episodes.json`.
2. Run from the repo root: `NODE_PATH=$(npm root -g) node projects/latent-fm-thumbnails/export.js`
3. Each episode becomes `out/<file>.png`.

| Field | Meaning |
|---|---|
| `file` | Output file name (no extension) |
| `series` | Series label, e.g. `LATENT SESSIONS`, `프롬프트 해부실`. Korean labels switch to Pretendard automatically |
| `episode` | e.g. `EP.01`, `#03` (optional) |
| `hook` | Main title. Wrap a word in `*word*` to colour it amber. Shrinks automatically to fit two lines |
| `sub` | Subtitle (optional) |
| `artist` | Shown as `WITH <name>` (optional) |
| `take` | Take number, shown as `TAKE 312` (optional, best for SESSIONS) |
| `photo` | Artist photo, path relative to this folder, e.g. `photos/ep01.jpg`. It fills the right half and fades into the type column. With no photo, a seeded particle-to-waveform field is drawn instead |
| `seed` | Changes the field's shape per episode |

Brand rule: amber means a human decision. Use `*…*` on the word that names what the person did (312번, 하나, 어디까지), not as general decoration.

The artist names in the samples are placeholders.
