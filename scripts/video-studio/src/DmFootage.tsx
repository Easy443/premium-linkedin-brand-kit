import React from "react";
import { AbsoluteFill, Sequence, Img, OffthreadVideo, Audio, staticFile, interpolate, useCurrentFrame, useVideoConfig, Easing, delayRender, continueRender } from "remotion";

const C = { biscuit: "#F3E8DA", raised: "#FBF6EF", esp: "#26160F", esp2: "#341F16", milk: "#7A4A2E", caramel: "#C9A27A", zest: "#EE8A2A", line: "#E0CDB6" };
const RING = "M 97.53 43.32 A 48 48 0 1 1 72.53 7.61";
const handle = delayRender("fonts");
Promise.all([
  new FontFace("YS", `url(${staticFile("ys.woff2")})`).load(),
  new FontFace("HG", `url(${staticFile("hg.woff2")})`, { weight: "100 900" }).load(),
]).then((fs) => { fs.forEach((f) => document.fonts.add(f)); continueRender(handle); });

const ease = Easing.bezier(0.2, 0.7, 0.2, 1);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const useIn = (at: number, dur = 16) => {
  const p = interpolate(useCurrentFrame(), [at, at + dur], [0, 1], { ...clamp, easing: ease });
  return { opacity: p, transform: `translateY(${(1 - p) * 28}px)` };
};
const serif: React.CSSProperties = { fontFamily: "YS", fontWeight: 400, lineHeight: 1.06, margin: 0, textShadow: "0 2px 24px rgba(20,10,6,.45)" };
const sans: React.CSSProperties = { fontFamily: "HG", margin: 0 };
const XF = 18; // cross-fade length in frames

// Full-bleed footage with a slow push-in and a brand-tinted scrim.
const Footage: React.FC<{ src: string; pos?: string; len: number; scrim?: string; zoom?: [number, number] }> = ({ src, pos = "50% 50%", len, scrim, zoom = [1.04, 1.12] }) => {
  const f = useCurrentFrame();
  const s = interpolate(f, [0, len], zoom);
  return (
    <AbsoluteFill style={{ background: C.esp, overflow: "hidden" }}>
      <OffthreadVideo src={staticFile(`clips/${src}.mp4`)} muted style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: pos, transform: `scale(${s})`, filter: "saturate(.9)" }} />
      <AbsoluteFill style={{ background: scrim ?? `linear-gradient(180deg, rgba(38,22,15,.55) 0%, rgba(38,22,15,.05) 32%, rgba(38,22,15,.25) 55%, rgba(38,22,15,.9) 100%)` }} />
    </AbsoluteFill>
  );
};
const Brand: React.FC = () => (
  <div style={{ position: "absolute", left: 72, top: 64, display: "flex", alignItems: "center", gap: 14, ...sans, fontSize: 28, fontWeight: 600, color: C.biscuit }}>
    <Img src={staticFile("symbol-reversed.svg")} style={{ height: 40 }} />Kaothar Oladosu
  </div>
);
const Tag: React.FC = () => <p style={{ position: "absolute", right: 72, top: 72, ...sans, fontSize: 24, color: C.biscuit, opacity: .8 }}>Example</p>;
const Bubble: React.FC<{ children: React.ReactNode; me?: boolean; style?: React.CSSProperties }> = ({ children, me, style }) => (
  <div style={{ maxWidth: 780, padding: "28px 34px", borderRadius: 34, borderBottomLeftRadius: me ? 34 : 8, borderBottomRightRadius: me ? 8 : 34, background: me ? C.zest : C.raised, color: C.esp, ...sans, fontSize: 36, lineHeight: 1.35, boxShadow: "0 18px 50px rgba(20,10,6,.35)", ...style }}>{children}</div>
);
const Small: React.FC<{ children: React.ReactNode; style?: React.CSSProperties }> = ({ children, style }) => (
  <p style={{ ...sans, fontSize: 25, fontWeight: 600, color: C.biscuit, marginBottom: 10, textShadow: "0 1px 10px rgba(0,0,0,.5)", ...style }}>{children}</p>
);

// A: the DM arrives
const A: React.FC<{ len: number }> = ({ len }) => (
  <AbsoluteFill>
    <Footage src="a-texting" pos="62% 50%" len={len} scrim="linear-gradient(180deg, rgba(38,22,15,.55) 0%, rgba(38,22,15,.2) 25%, rgba(38,22,15,.75) 50%, rgba(38,22,15,.95) 100%)" />
    <Brand />
    <div style={{ position: "absolute", left: 72, right: 72, bottom: 120 }}>
      <p style={{ ...serif, fontSize: 190, color: C.zest, ...useIn(6, 20) }}>2:07 am</p>
      <p style={{ ...sans, fontSize: 44, lineHeight: 1.3, color: C.biscuit, marginTop: 24, ...useIn(26) }}>A customer finds your page and sends a message.</p>
      <div style={{ marginTop: 40, ...useIn(70, 18) }}><Small>New message</Small><Bubble>Hi! How much is this, and can I book for Saturday?</Bubble></div>
    </div>
  </AbsoluteFill>
);
// B: the owner is asleep
const B: React.FC<{ len: number }> = ({ len }) => (
  <AbsoluteFill>
    <Footage src="b-sleeping" pos="40% 50%" len={len} zoom={[1.1, 1.02]} />
    <Brand />
    <div style={{ position: "absolute", left: 72, right: 72, bottom: 140 }}>
      <p style={{ ...serif, fontSize: 96, color: C.biscuit, ...useIn(12) }}>You're asleep.</p>
      <p style={{ ...serif, fontSize: 96, color: C.zest, ...useIn(36) }}>The message waits.</p>
    </div>
  </AbsoluteFill>
);
const Row: React.FC<{ at: number; time: string; text: string }> = ({ at, time, text }) => (
  <div style={{ display: "flex", gap: 30, alignItems: "baseline", padding: "22px 0", borderTop: "2px solid rgba(243,232,218,.25)", ...useIn(at) }}>
    <span style={{ ...serif, fontSize: 48, color: C.caramel, minWidth: 210 }}>{time}</span>
    <span style={{ ...sans, fontSize: 36, lineHeight: 1.3, color: C.biscuit }}>{text}</span>
  </div>
);
// C: without a system
const Cc: React.FC<{ len: number }> = ({ len }) => (
  <AbsoluteFill>
    <Footage src="c-busy" pos="60% 30%" len={len} zoom={[1.0, 1.06]} scrim="linear-gradient(180deg, rgba(38,22,15,.6) 0%, rgba(38,22,15,.15) 30%, rgba(38,22,15,.7) 52%, rgba(38,22,15,.94) 100%)" />
    <Brand /><Tag />
    <div style={{ position: "absolute", left: 72, right: 72, bottom: 100 }}>
      <p style={{ ...serif, fontSize: 84, color: C.biscuit, ...useIn(8) }}>Without a system</p>
      <div style={{ marginTop: 36 }}>
        <Row at={30} time="9:40 am" text="You see it between other jobs." />
        <Row at={75} time="11:15 am" text="You reply with prices and times." />
      </div>
      <p style={{ ...serif, fontSize: 60, color: C.zest, marginTop: 40, ...useIn(130) }}>They've already booked with someone who answered first.</p>
    </div>
  </AbsoluteFill>
);
// D: with one automation
const D: React.FC<{ len: number }> = ({ len }) => (
  <AbsoluteFill>
    <Footage src="d-laptop" pos="55% 50%" len={len} scrim="rgba(38,22,15,.62)" />
    <Brand /><Tag />
    <div style={{ position: "absolute", left: 72, right: 72, top: 200 }}>
      <p style={{ ...serif, fontSize: 84, color: C.biscuit, ...useIn(6) }}>With one automation</p>
      <div style={{ marginTop: 50, display: "flex", flexDirection: "column", gap: 26 }}>
        <div style={useIn(26)}><Small>2:07 am</Small><Bubble>Hi! How much is this, and can I book for Saturday?</Bubble></div>
        <div style={{ alignSelf: "flex-end", textAlign: "right", ...useIn(70) }}><Small>2:08 am, instant reply</Small>
          <Bubble me style={{ textAlign: "left" }}>Hi, thanks for messaging! Prices are in this list. Saturday has 10am and 2pm free. <b style={{ fontWeight: 700, textDecoration: "underline" }}>Book here</b></Bubble></div>
        <div style={useIn(165)}><Small>2:11 am</Small>
          <div style={{ display: "inline-flex", alignItems: "center", gap: 18, padding: "22px 34px", borderRadius: 999, background: C.biscuit, color: C.esp, ...sans, fontSize: 36, fontWeight: 600, boxShadow: "0 18px 50px rgba(20,10,6,.35)" }}><span style={{ width: 22, height: 22, borderRadius: "50%", background: C.zest }} />Booked: Saturday, 10am</div></div>
      </div>
    </div>
  </AbsoluteFill>
);
// E: wake up to a booking
const E: React.FC<{ len: number }> = ({ len }) => (
  <AbsoluteFill>
    <Footage src="e-salon" pos="35% 40%" len={len} />
    <Brand />
    <div style={{ position: "absolute", left: 72, right: 72, bottom: 140 }}>
      <p style={{ ...serif, fontSize: 92, color: C.biscuit, ...useIn(10) }}>You wake up to a confirmed booking.</p>
      <p style={{ ...sans, fontSize: 40, fontWeight: 600, color: C.zest, marginTop: 22, textShadow: "0 1px 12px rgba(0,0,0,.5)", ...useIn(40) }}>Saturday, 10am: they walk in.</p>
    </div>
  </AbsoluteFill>
);
// F: the point
const F: React.FC<{ len: number }> = ({ len }) => (
  <AbsoluteFill>
    <Footage src="f-store" pos="55% 45%" len={len} scrim="linear-gradient(180deg, rgba(38,22,15,.5) 0%, rgba(38,22,15,.35) 40%, rgba(38,22,15,.92) 100%)" />
    <Brand />
    <div style={{ position: "absolute", left: 72, right: 72, bottom: 130 }}>
      <p style={{ ...serif, fontSize: 84, color: C.biscuit, ...useIn(4) }}>Same customer.</p>
      <p style={{ ...serif, fontSize: 84, color: C.biscuit, ...useIn(16) }}>Same business.</p>
      <p style={{ ...serif, fontSize: 84, color: C.zest, marginTop: 24, ...useIn(32) }}>Whoever answers first usually wins.</p>
    </div>
  </AbsoluteFill>
);
// G: end card, the loop draws itself
const G: React.FC = () => {
  const f = useCurrentFrame();
  const draw = interpolate(f, [8, 44], [100, 0], { ...clamp, easing: ease });
  const dot = interpolate(f, [40, 52], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: C.esp }}>
      <div style={{ position: "absolute", left: 340, top: 200, width: 400, height: 400 }}>
        <Img src={staticFile("kaothar-white-wall.jpg")} style={{ position: "absolute", inset: "7%", width: "86%", height: "86%", borderRadius: "50%", objectFit: "cover", objectPosition: "50% 30%", opacity: interpolate(f, [10, 28], [0, 1], clamp) }} />
        <svg viewBox="0 0 100 100" style={{ position: "absolute", inset: 0, overflow: "visible" }}>
          <path d={RING} fill="none" stroke={C.caramel} strokeWidth={2.2} strokeLinecap="round" pathLength={100} strokeDasharray={100} strokeDashoffset={draw} />
          <circle cx={83.94} cy={16.06} r={3.2 * dot} fill={C.zest} />
        </svg>
      </div>
      <div style={{ position: "absolute", left: 80, right: 80, top: 690, textAlign: "center" }}>
        <p style={{ ...serif, textShadow: "none", fontSize: 68, color: C.biscuit, ...useIn(36) }}>Marketing that gets you noticed. AI that does the busywork.</p>
        <p style={{ ...sans, fontSize: 34, color: C.caramel, marginTop: 36, ...useIn(54) }}>Kaothar Oladosu</p>
        <div style={{ display: "inline-block", marginTop: 36, padding: "24px 44px", borderRadius: 999, background: C.zest, color: C.esp, ...sans, fontSize: 34, fontWeight: 600, ...useIn(66) }}>Book a call: link in the post</div>
      </div>
    </AbsoluteFill>
  );
};

// Each scene fades in over the previous one (cross-dissolve) and gently fades its own content out.
const Fade: React.FC<{ len: number; first?: boolean; children: React.ReactNode }> = ({ len, first, children }) => {
  const f = useCurrentFrame();
  const o = first ? 1 : interpolate(f, [0, XF], [0, 1], { ...clamp, easing: Easing.inOut(Easing.ease) });
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>;
};
type S = [number, React.FC<{ len: number }>];
const plan: S[] = [[150, A], [120, B], [240, Cc], [270, D], [120, E], [105, F], [135, G as React.FC<{ len: number }>]];
export const FOOTAGE_FRAMES = plan.reduce((t, [l]) => t + l, 0) - XF * (plan.length - 1);

export const DmFootage: React.FC = () => {
  const { durationInFrames } = useVideoConfig();
  const f = useCurrentFrame();
  let from = 0;
  const music = interpolate(f, [0, 30, durationInFrames - 60, durationInFrames], [0, 0.32, 0.32, 0], clamp);
  return (
    <AbsoluteFill style={{ background: C.esp }}>
      {plan.map(([len, Scene], i) => {
        const start = from; from += len - XF;
        return <Sequence key={i} from={start} durationInFrames={len}><Fade len={len} first={i === 0}><Scene len={len} /></Fade></Sequence>;
      })}
      <Audio src={staticFile("music.mp3")} volume={music} />
    </AbsoluteFill>
  );
};
