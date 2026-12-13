"""Transcribe a video/audio file into Remotion Caption JSON (word-level).

Usage: python scripts/transcribe.py <input.mp4> <output.json> [model]
Models: tiny.en, base.en (default, fast), small.en (more accurate), medium.en, large-v3 (any language).
"""
import json
import sys

from faster_whisper import WhisperModel


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, out = sys.argv[1], sys.argv[2]
    model_name = sys.argv[3] if len(sys.argv) > 3 else "base.en"

    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segments, info = model.transcribe(src, word_timestamps=True, vad_filter=True)

    captions = []
    for seg in segments:
        words = list(seg.words or [])
        for i, w in enumerate(words):
            start_ms = round(w.start * 1000)
            end_ms = round(w.end * 1000)
            captions.append(
                {
                    "text": w.word if w.word.startswith(" ") else " " + w.word,
                    "startMs": start_ms,
                    "endMs": end_ms,
                    "timestampMs": round((start_ms + end_ms) / 2),
                    "confidence": round(w.probability, 3),
                    # start a new caption page at the end of each sentence/segment
                    **({"pageBreakAfter": True} if i == len(words) - 1 else {}),
                }
            )

    with open(out, "w") as f:
        json.dump(captions, f, indent=2)
    print(f"{len(captions)} words, language={info.language}, duration={info.duration:.1f}s -> {out}")


if __name__ == "__main__":
    main()
