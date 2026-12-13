---
name: ugc-video-editor
description: Edit raw UGC / talking-head / selfie clips into captioned, branded vertical reels using the local toolkit in ~/video-toolkit (auto-editor silence cutting, faster-whisper word-level captions, Remotion template with hook title, brand-colored word-highlight captions and CTA end card, rendered 1080x1920). Use whenever the user wants to edit a UGC video, cut silences/pauses, add captions or subtitles to a clip, make a TikTok/Reel/Shorts ad from raw footage, brand a video for a client, or make hook/CTA variations of a clip.
---

# UGC video editor

The toolkit lives in `~/video-toolkit` (see its README.md). Do not reinstall anything; if a tool is missing, say so.

- Pipeline: `~/video-toolkit/make-ugc.sh <input> <output-name> [whisper-model]` -> `~/video-toolkit/out/<name>-9x16.mp4`
- Template: `~/video-toolkit/ugc-captions` (Remotion). Branding lives in `src/Root.tsx` `defaultProps`: `hook`, `ctaTitle`, `ctaSubtitle`, `brandColor`. Caption style is `src/UgcCaptions.tsx`; layout is `src/UgcReel.tsx`.
- Tools on PATH for this toolkit: `export PATH=~/video-toolkit/bin:~/video-toolkit/.venv/bin:$PATH` (ffmpeg 7.1, auto-editor, python with faster-whisper). There is no ffprobe: read duration with `ffmpeg -i file 2>&1 | grep Duration`.

## Workflow

1. **Collect the brief** (ask only for what's missing, defaults in brackets): clip path, client/brand name, brand color hex, hook text (first 2.5s, max ~8 words), end card title + subtitle ["Shop now" / "Link in bio"], speaker language [English].
   Before the first render, check free disk space (`df -h ~`); warn if under 3 GB.
2. **Set branding**: edit `defaultProps` in `~/video-toolkit/ugc-captions/src/Root.tsx`. Keep it an inline object literal. Leave the `// duration:` and `// captions:` marker comments intact: `make-ugc.sh` rewrites what's between them.
3. **Run** `~/video-toolkit/make-ugc.sh "<clip>" <client>-<slug>` in the background if the clip is over ~1 minute. Model choice: `base.en` (fast default), `small.en` (better accuracy, recommended for client delivery), `large-v3` (non-English).
4. **Check the output yourself before reporting**: pull 4 frames (start, 1/3, 2/3, last 1.5s) with ffmpeg, hstack them into a contact sheet, and look at it. Check: hook readable and balanced, captions inside the frame with no overflow, highlight visible, end card not covering the speaker's face badly. Read `~/video-toolkit/work/<name>/captions.json` text and flag likely mis-hearings (brand names, product names) - fix them by editing the caption `text` in `src/UgcReel.tsx` and re-render with `cd ~/video-toolkit/ugc-captions && npx remotion render UgcReel ../out/<name>-9x16.mp4`.
5. **Variations** (when asked for several hooks/CTAs): change `defaultProps` and re-render only (skip cut + transcribe), naming each `<name>-hookA-9x16.mp4`, etc. Or pass props without editing files: `npx remotion render UgcReel out.mp4 --props='{"hook":"...","ctaTitle":"...","ctaSubtitle":"...","brandColor":"#..."}'`.
6. **Other aspect ratios** (4:5 1080x1350, 1:1 1080x1080): add a second `<Composition>` in Root.tsx with that size and adjusted caption `top`; don't overwrite the 9:16 one.

## Rules
- Each client's footage and outputs stay in `~/video-toolkit/work/<name>` and `out/`; `public/clip.mp4` is overwritten by every run, so render one client at a time.
- Don't invent claims, prices or testimonials in hook/CTA text; use the client's own wording.
- Never upload or post the video anywhere; deliver the local file path.
- Remotion is free for individuals/teams up to 3; mention licensing if the user is a larger company.
