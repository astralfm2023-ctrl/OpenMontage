# LATENT FM Teaser — Art Direction

## taste_profile
- design_read: Late-night independent broadcast for AI-music makers. It should feel quiet, precise and humane. Everything visible is an argument that a person chose the result. No hype and no "AI magic" sparkle.
- visual_variance: 5 · motion_intensity: 4 · information_density: 2
- palette_discipline: Midnight Ink #0E0F1A ground. Latent Violet #7B5CFF marks what the model produced. Signal Amber #FFB547 marks a human decision and nothing else. Paper #F2EFE8 is for type. Flat colour only: no gradients or glows on backgrounds.
- signature device: the *convergence* — scattered particles collapse into one waveform at the exact moment the sound logo resolves. It appears once (S4), and its shape carries into the wordmark's A crossbar (S5).
- anti_patterns: purple gradient backgrounds, lens flares, glitch-for-the-sake-of-glitch, robot/brain iconography, stock "AI" circuit lines, amber used decoratively.
- type: JetBrains Mono (prompt and labels: the machine's register). Pretendard (wordmark and slogan: the human's register).

## Easing palette (≥3 distinct)
- `power2.inOut`: drift and camera
- `expo.out`: amber touches and reveals
- `back.out(1.4)`: wordmark letters settling
- `sine.inOut`: waveform breathing and fades

## Scene plan (30 s, 1920×1080, 30 fps)

| id | time | primary subject | why this beat exists | differs from neighbours by |
|---|---|---|---|---|
| S1 prompt | 0.0–4.0 | Typed mono prompt line `> a song nobody has heard yet` with amber caret | Starts with a human intention, not the machine | Pure typography in a black void, no particles |
| S2 latent | 4.0–12.0 | Violet particle cloud drifting in a noise field, born out of the prompt's letters | Shows the model's raw possibility space: beautiful but undirected | Wide field, constant slow motion, no type except a tiny counter |
| S3 touches | 12.0–19.0 | Three amber pulses ripple through the cloud; touched particles turn amber and half-align. Captions: 가사를 쓰고 / 312번을 듣고 / 하나를 고른다 | Human decisions impose order | Discrete event-driven motion (pulses) vs S2's continuous drift |
| S4 convergence | 19.0–24.0 | Every particle snaps into a single breathing waveform with three amber nodes (signature device); sound logo resolves | The payoff: a song exists | Single centred line, maximal order |
| S5 wordmark | 24.0–30.0 | Waveform compresses into the A crossbar of `LATENT FM`; slogan 프롬프트 너머의 사람을 듣다 / Hear the human behind the prompt.; footer `88.0 · AI MUSIC STORIES` | Brand lock-up and promise | Static typographic lock-up, stillness after motion |

## Sound design
- Bed: LumiMusic V5.5 take `729b22aa…_1` (builds to about 20 s, resolves around 31 s), ducked −4 dB under the sound logo.
- Touch pings at 12.8 / 14.8 / 16.8 s: soft sine bells (C#6, E6, A6).
- Sound logo at 19.0–21.0 s: band-passed white noise narrowing for 0.6 s, then a three-note motif A3 → E4 → C#5 (19.6 / 20.0 / 20.4 s) with a long tail.
- Wordmark at 25.0 s: low sub swell plus a quiet A2 tone.
