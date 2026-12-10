# LATENT FM — Brand Teaser

This is a 30-second brand teaser for LATENT FM. The brand plan is in `docs/brand/latent-fm-brand-plan.md`. The concept is "Convergence": violet particles (what the model made) are ordered by amber touches (human decisions), collapse into one waveform, and that waveform becomes the A crossbar of the wordmark.

| File | What it is |
|---|---|
| `renders/latent-fm-teaser-16x9.mp4` | Final 1920×1080 with audio |
| `renders/latent-fm-teaser-9x16.mp4` | Final 1080×1920 (Shorts / Reels) with audio |
| `renders/latent-fm-opening-5s.mp4` | 5 s opening sting for LATENT SESSIONS (1920×1080, audio, fades in/out of black) |
| `renders/latent-fm-outro-15s.mp4` | 15 s outro / YouTube end screen (1920×1080, audio) |
| `art-direction.md` | taste_profile, scene plan, sound design |
| `hf/index.html` | HyperFrames composition, 16:9 |
| `hf-vertical/index.html` | HyperFrames composition, 9:16 |
| `hf-opening/index.html` | HyperFrames composition, 5 s opening sting |
| `hf-outro/index.html` | HyperFrames composition, 15 s outro / end screen |
| `assets/audio/make_sfx.py` | Procedural sound logo and SFX, frame-locked to the timeline |
| `assets/audio/make_opening_sfx.py` | Sound for the 5 s sting (SFX only, no music bed; gain −2.9 dB → −14 LUFS) |
| `assets/audio/make_outro_sfx.py` | Outro accents (motif + node pings), mixed −3 dB over music bed 17–32 s, fade-in 1.2 s, fade-out from 13.6 s, → −14 LUFS |
| `artifacts/decision_log.json` | Approved production decisions |

## Regenerate

```bash
# video (from repo root): render_runtime=hyperframes, composition_mode=atelier
python -c "from tools.tool_registry import registry; registry.discover(); print(registry._tools['video_compose'].execute({'operation':'render','output_path':'projects/latent-fm-teaser/renders/teaser_video.mp4','workspace_path':'projects/latent-fm-teaser/hf','edit_decisions':{'render_runtime':'hyperframes','composition_mode':'atelier','cuts':[]},'asset_manifest':{'assets':[]},'fps':30,'quality':'high'}).success)"

# sound design
python projects/latent-fm-teaser/assets/audio/make_sfx.py sfx.wav
```

The music bed is not committed. It was generated with LumiMusic (V5.5, track `729b22aa-b734-4b20-8f31-c43f9e58b67b_1`) and can be downloaded again from the LumiMusic library. Mix it with the SFX as follows: bed ducked −4 dB between 19 and 22 s, fade-in 0.4 s, fade-out from 28.6 s, then gain to −14 LUFS integrated.

Third-party assets: GSAP 3.14.2 (GSAP standard no-charge license), Pretendard and JetBrains Mono (SIL OFL 1.1, notices in `assets/fonts/`).

## Outro: placing the YouTube end screen

Set the end screen to the last 15 s in YouTube Studio, then place elements over the frames drawn in the video:

| Element | Frame in video (px, 1920×1080) | Relative position |
|---|---|---|
| Video (next episode) | x 1160, y 150, 640×360 | left 60.4%, top 13.9%, width 33.3% |
| Video / playlist (recommended) | x 1160, y 590, 640×360 | left 60.4%, top 54.6%, width 33.3% |
| Subscribe | circle centre (240, 730), Ø 240 | centre 12.5% / 67.6% |

YouTube snaps elements to its own grid, so expect a few pixels of drift. The amber corners give some slack.
