# LATENT FM — Channel Art

| File | Size | Use |
|---|---|---|
| `out/latent-fm-profile-800.png` | 800×800 | YouTube / Instagram / Discord / X profile (safe in a circle crop) |
| `out/latent-fm-youtube-banner-2560x1440.png` | 2560×1440 | YouTube banner. Wordmark, slogan and info line sit inside the 1546×423 all-device safe area |
| `out/latent-fm-podcast-cover-3000.png` | 3000×3000 | Spotify / Apple Podcasts cover |

These use the same visual language as the teaser (`projects/latent-fm-teaser`): violet particles (the model) converging into a waveform, amber marking human decisions, and a waveform as the A crossbar.

Regenerate from the repo root with `NODE_PATH=$(npm root -g) node projects/latent-fm-channel-art/export.js`. It renders `art.html` with Playwright at the exact pixel sizes. Particle placement is seeded, so output is reproducible.

Fonts: Pretendard and JetBrains Mono (SIL OFL 1.1). License notices are in `fonts/`.
