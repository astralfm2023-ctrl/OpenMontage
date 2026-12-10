# LATENT FM — Brand Teaser

This is a 30-second brand teaser for LATENT FM. The brand plan is in `docs/brand/latent-fm-brand-plan.md`. The concept is "Convergence": violet particles (what the model made) are ordered by amber touches (human decisions), collapse into one waveform, and that waveform becomes the A crossbar of the wordmark.

| File | What it is |
|---|---|
| `renders/latent-fm-teaser-16x9.mp4` | Final 1920×1080 with audio |
| `renders/latent-fm-teaser-9x16.mp4` | Final 1080×1920 (Shorts / Reels) with audio |
| `renders/latent-fm-opening-5s.mp4` | 5 s opening sting for LATENT SESSIONS (1920×1080, audio, fades in/out of black) |
| `art-direction.md` | taste_profile, scene plan, sound design |
| `hf/index.html` | HyperFrames composition, 16:9 |
| `hf-vertical/index.html` | HyperFrames composition, 9:16 |
| `hf-opening/index.html` | HyperFrames composition, 5 s opening sting |
| `assets/audio/make_sfx.py` | Procedural sound logo and SFX, frame-locked to the timeline |
| `assets/audio/make_opening_sfx.py` | Sound for the 5 s sting (SFX only, no music bed; gain −2.9 dB → −14 LUFS) |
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
