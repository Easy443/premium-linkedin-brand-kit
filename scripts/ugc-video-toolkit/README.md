# Video toolkit

## One command: raw UGC clip -> captioned 9:16 reel
```
./make-ugc.sh ~/Downloads/selfie.mov client-ad-01            # fast (base.en)
./make-ugc.sh ~/Downloads/selfie.mov client-ad-01 small.en   # more accurate captions
./make-ugc.sh ~/Downloads/clip.mp4  client-ad-01 large-v3    # non-English
```
Output: `out/<name>-9x16.mp4`. Steps: auto-editor cuts silences -> faster-whisper transcribes word by word -> captions go into the Remotion template -> render.

## Change the branding
Edit `defaultProps` in `ugc-captions/src/Root.tsx`: `hook`, `ctaTitle`, `ctaSubtitle`, `brandColor`.
Or tweak visually: `cd ugc-captions && npm run dev` opens Remotion Studio (fix caption typos there too).

## Tools on their own
Add to PATH: `export PATH=~/video-toolkit/bin:~/video-toolkit/.venv/bin:$PATH`
- `ffmpeg` (7.1): convert, resize, compress
- `auto-editor clip.mp4 --margin 0.15s`: remove silences
- `python scripts/transcribe.py clip.mp4 captions.json small.en`: word-level captions as JSON

## Notes
- `ffprobe` is not included (only ffmpeg). Install Homebrew + `brew install ffmpeg` if you need it.
- Remotion is free for individuals and teams up to 3; larger companies need a license.
- The first run of each Whisper model downloads it (base.en ~140 MB, small.en ~480 MB).
