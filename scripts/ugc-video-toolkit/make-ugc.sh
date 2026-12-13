#!/bin/zsh
# One-command UGC edit: cut silences -> transcribe -> branded captions -> render 9:16.
#
# Usage:
#   ./make-ugc.sh raw.mp4 [output-name] [whisper-model]
# Example:
#   ./make-ugc.sh ~/Downloads/selfie.mov serum-ad small.en
#
# Change the hook, CTA and brand color in ugc-captions/src/Root.tsx (defaultProps),
# or live in Remotion Studio: cd ugc-captions && npm run dev
set -euo pipefail

TK="${0:A:h}"
export PATH="$TK/bin:$TK/.venv/bin:$PATH"

IN="${1:?Usage: ./make-ugc.sh raw.mp4 [output-name] [whisper-model]}"
NAME="${2:-${${IN:t}%.*}}"
MODEL="${3:-base.en}"
WORK="$TK/work/$NAME"
PROJ="$TK/ugc-captions"
mkdir -p "$WORK" "$TK/out"

echo "1/4 Cutting silences..."
auto-editor "$IN" --margin 0.15s --no-open -o "$WORK/cut.mp4" >/dev/null 2>&1
cp "$WORK/cut.mp4" "$PROJ/public/clip.mp4"

echo "2/4 Transcribing ($MODEL)..."
python -I "$TK/scripts/transcribe.py" "$WORK/cut.mp4" "$WORK/captions.json" "$MODEL" 2>/dev/null

DUR=$( { ffmpeg -hide_banner -i "$WORK/cut.mp4" 2>&1 || true; } | sed -n 's/.*Duration: \([0-9:.]*\).*/\1/p' | awk -F: '{print $1*3600+$2*60+$3}')

echo "3/4 Adding captions to template..."
python -I "$TK/scripts/inject_captions.py" "$WORK/captions.json" "$DUR" "$PROJ"

echo "4/4 Rendering 1080x1920..."
(cd "$PROJ" && npx remotion render UgcReel "$TK/out/$NAME-9x16.mp4" --log=error)

echo "Done: $TK/out/$NAME-9x16.mp4"
