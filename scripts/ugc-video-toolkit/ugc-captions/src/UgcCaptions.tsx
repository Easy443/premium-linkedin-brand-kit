import type { Caption } from "@remotion/captions";
import { createTikTokStyleCaptions } from "@remotion/captions";
import React, { useMemo } from "react";
import {
  Interactive,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
  type InteractiveTransformProps,
  type InteractivitySchema,
  type SequenceProps,
} from "remotion";

// Word-by-word UGC captions: short pages, bold outlined text,
// the word being spoken pops in the brand color.
type UgcCaptionsProps = InteractiveTransformProps &
  Pick<SequenceProps, "width"> & {
    readonly captions: Caption[];
    readonly combineTokensWithinMilliseconds?: number;
    readonly highlightColor?: string;
    readonly fontSize?: number;
  };

const schema = {
  ...Interactive.captionsSchema,
  width: { type: "number", min: 1, step: 1, default: undefined, description: "Caption area width", hiddenFromList: false },
  combineTokensWithinMilliseconds: { type: "number", min: 0, step: 50, default: 1200, description: "Words per page (ms window)", hiddenFromList: false },
  fontSize: { type: "number", min: 20, step: 1, default: 84, description: "Font size", hiddenFromList: false },
} as const satisfies InteractivitySchema;

const UgcCaptionsContent: React.FC<UgcCaptionsProps> = ({
  captions,
  combineTokensWithinMilliseconds = 1200,
  highlightColor = "#ffd400",
  fontSize = 84,
  style,
  width = 920,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pages = useMemo(
    () => createTikTokStyleCaptions({ captions, combineTokensWithinMilliseconds }).pages,
    [captions, combineTokensWithinMilliseconds],
  );
  const nowMs = (frame / fps) * 1000;
  const page = pages.find((p) => nowMs >= p.startMs && nowMs < p.startMs + p.durationMs);
  if (!page) return <div style={{ width, ...style }} />;

  const pop = interpolate(nowMs - page.startMs, [0, 120], [0.85, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div style={{ display: "flex", justifyContent: "center", width, ...style }}>
      <div
        style={{
          fontFamily: "Inter, 'Helvetica Neue', Arial, sans-serif",
          fontWeight: 900,
          fontSize,
          lineHeight: 1.1,
          textAlign: "center",
          textTransform: "uppercase",
          textWrap: "balance",
          maxWidth: width,
          color: "white",
          WebkitTextStroke: `${Math.round(fontSize / 14)}px black`,
          paintOrder: "stroke fill",
          textShadow: "0 8px 20px rgba(0,0,0,0.45)",
          scale: String(pop),
        }}
      >
        {page.tokens.map((t) => {
          const active = nowMs >= t.fromMs && nowMs < t.toMs;
          return (
            <span key={t.fromMs} style={{ color: active ? highlightColor : "white", whiteSpace: "pre-wrap" }}>
              {t.text}
            </span>
          );
        })}
      </div>
    </div>
  );
};

export const UgcCaptions = Interactive.create({
  Component: UgcCaptionsContent,
  componentName: "<UgcCaptions>",
  schema,
});
