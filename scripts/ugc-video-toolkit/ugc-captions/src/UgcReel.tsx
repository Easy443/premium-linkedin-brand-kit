import { UgcCaptions } from "./UgcCaptions";
import { Video } from "@remotion/media";
import {
  AbsoluteFill,
  Easing,
  Interactive,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

export type UgcReelProps = {
  readonly hook: string;
  readonly ctaTitle: string;
  readonly ctaSubtitle: string;
  readonly brandColor: string;
};

const HookTitle: React.FC<{ text: string; color: string }> = ({ text, color }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = interpolate(frame, [0, 0.4 * fps], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.16, 1, 0.3, 1),
  });
  return (
    <Interactive.Div
      name="Hook"
      style={{
        position: "absolute",
        top: 220,
        left: 80,
        right: 80,
        textAlign: "center",
        fontFamily: "Inter, Helvetica, Arial, sans-serif",
        fontWeight: 900,
        fontSize: 92,
        textWrap: "balance",
        lineHeight: 1.05,
        color: "white",
        textShadow: "0 6px 24px rgba(0,0,0,0.55)",
        opacity: enter,
        translate: `0px ${(1 - enter) * 40}px`,
      }}
    >
      <span style={{ background: color, padding: "6px 22px", borderRadius: 18, boxDecorationBreak: "clone", WebkitBoxDecorationBreak: "clone" }}>
        {text}
      </span>
    </Interactive.Div>
  );
};

const EndCard: React.FC<{ title: string; subtitle: string; color: string }> = ({ title, subtitle, color }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = interpolate(frame, [0, 0.35 * fps], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.16, 1, 0.3, 1),
  });
  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(180deg, rgba(0,0,0,0) 35%, ${color} 100%)`,
        opacity: enter,
        justifyContent: "flex-end",
        alignItems: "center",
        paddingBottom: 260,
        fontFamily: "Inter, Helvetica, Arial, sans-serif",
        color: "white",
        textAlign: "center",
      }}
    >
      <div style={{ fontSize: 104, fontWeight: 900, scale: String(0.9 + 0.1 * enter) }}>{title}</div>
      <div style={{ fontSize: 48, fontWeight: 600, marginTop: 18, opacity: 0.92 }}>{subtitle}</div>
    </AbsoluteFill>
  );
};

export const UgcReel: React.FC<UgcReelProps> = ({ hook, ctaTitle, ctaSubtitle, brandColor }) => {
  const { fps, durationInFrames } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      <Sequence name="Clip" durationInFrames={durationInFrames}>
        <Video
          name="UGC footage"
          src={staticFile("clip.mp4")}
          objectFit="cover"
          style={{ width: "100%", height: "100%" }}
        />
        <UgcCaptions
          name="Captions"
          width={920}
          fontSize={84}
          highlightColor={brandColor}
          combineTokensWithinMilliseconds={800}
          style={{ position: "absolute", top: 1180, translate: "80px 0px" }}
          captions={[
            // captions:start
            {"text": " Okay", "startMs": 0, "endMs": 220, "timestampMs": 110, "confidence": 0.402},
            {"text": " so", "startMs": 220, "endMs": 500, "timestampMs": 360, "confidence": 0.93},
            {"text": " I", "startMs": 500, "endMs": 680, "timestampMs": 590, "confidence": 0.964},
            {"text": " have", "startMs": 680, "endMs": 860, "timestampMs": 770, "confidence": 0.995},
            {"text": " to", "startMs": 860, "endMs": 1000, "timestampMs": 930, "confidence": 0.998},
            {"text": " tell", "startMs": 1000, "endMs": 1220, "timestampMs": 1110, "confidence": 0.999},
            {"text": " you", "startMs": 1220, "endMs": 1400, "timestampMs": 1310, "confidence": 0.997},
            {"text": " about", "startMs": 1400, "endMs": 1640, "timestampMs": 1520, "confidence": 0.998},
            {"text": " this,", "startMs": 1640, "endMs": 1960, "timestampMs": 1800, "confidence": 0.998},
            {"text": " I've", "startMs": 2360, "endMs": 2540, "timestampMs": 2450, "confidence": 0.954},
            {"text": " tried", "startMs": 2540, "endMs": 2760, "timestampMs": 2650, "confidence": 0.998},
            {"text": " every", "startMs": 2760, "endMs": 2980, "timestampMs": 2870, "confidence": 0.996},
            {"text": " serum", "startMs": 2980, "endMs": 3360, "timestampMs": 3170, "confidence": 0.999},
            {"text": " out", "startMs": 3360, "endMs": 3580, "timestampMs": 3470, "confidence": 0.999},
            {"text": " there,", "startMs": 3580, "endMs": 3880, "timestampMs": 3730, "confidence": 0.999},
            {"text": " and", "startMs": 4120, "endMs": 4280, "timestampMs": 4200, "confidence": 0.99},
            {"text": " nothing", "startMs": 4280, "endMs": 4540, "timestampMs": 4410, "confidence": 0.995},
            {"text": " worked,", "startMs": 4540, "endMs": 4880, "timestampMs": 4710, "confidence": 0.999, "pageBreakAfter": true},
            {"text": " then", "startMs": 5200, "endMs": 5320, "timestampMs": 5260, "confidence": 0.973},
            {"text": " I", "startMs": 5320, "endMs": 5500, "timestampMs": 5410, "confidence": 0.988},
            {"text": " found", "startMs": 5500, "endMs": 5760, "timestampMs": 5630, "confidence": 0.99},
            {"text": " this", "startMs": 5760, "endMs": 6000, "timestampMs": 5880, "confidence": 0.999},
            {"text": " one,", "startMs": 6000, "endMs": 6260, "timestampMs": 6130, "confidence": 0.991},
            {"text": " two", "startMs": 6680, "endMs": 6900, "timestampMs": 6790, "confidence": 0.63},
            {"text": " weeks", "startMs": 6900, "endMs": 7140, "timestampMs": 7020, "confidence": 0.999},
            {"text": " later,", "startMs": 7140, "endMs": 7520, "timestampMs": 7330, "confidence": 0.999},
            {"text": " my", "startMs": 7800, "endMs": 7980, "timestampMs": 7890, "confidence": 0.986},
            {"text": " skin", "startMs": 7980, "endMs": 8220, "timestampMs": 8100, "confidence": 0.999},
            {"text": " has", "startMs": 8220, "endMs": 8460, "timestampMs": 8340, "confidence": 0.998},
            {"text": " never", "startMs": 8460, "endMs": 8760, "timestampMs": 8610, "confidence": 1.0},
            {"text": " looked", "startMs": 8760, "endMs": 8960, "timestampMs": 8860, "confidence": 0.992},
            {"text": " better,", "startMs": 8960, "endMs": 9200, "timestampMs": 9080, "confidence": 1.0},
            {"text": " link", "startMs": 9620, "endMs": 9780, "timestampMs": 9700, "confidence": 0.674},
            {"text": " is", "startMs": 9780, "endMs": 10000, "timestampMs": 9890, "confidence": 0.999},
            {"text": " in", "startMs": 10000, "endMs": 10140, "timestampMs": 10070, "confidence": 0.999},
            {"text": " my", "startMs": 10140, "endMs": 10320, "timestampMs": 10230, "confidence": 0.998, "pageBreakAfter": true},
            {"text": " bio.", "startMs": 10320, "endMs": 10500, "timestampMs": 10410, "confidence": 0.982, "pageBreakAfter": true},            // captions:end
          ]}
        />
      </Sequence>
      <Sequence name="Hook" durationInFrames={2.5 * fps}>
        <HookTitle text={hook} color={brandColor} />
      </Sequence>
      <Sequence name="End card" from={durationInFrames - 2 * fps}>
        <EndCard title={ctaTitle} subtitle={ctaSubtitle} color={brandColor} />
      </Sequence>
    </AbsoluteFill>
  );
};
