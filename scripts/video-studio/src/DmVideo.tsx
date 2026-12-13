import React from "react";
import { AbsoluteFill, Sequence, Img, staticFile, interpolate, useCurrentFrame, Easing, delayRender, continueRender } from "remotion";

// Brand
const C = { biscuit: "#F3E8DA", raised: "#FBF6EF", esp: "#26160F", esp2: "#341F16", milk: "#7A4A2E", caramel: "#C9A27A", zest: "#EE8A2A", line: "#E0CDB6" };
const RING = "M 97.53 43.32 A 48 48 0 1 1 72.53 7.61";

// Load brand fonts before rendering any frame.
const handle = delayRender("fonts");
Promise.all([
  new FontFace("YS", `url(${staticFile("ys.woff2")})`).load(),
  new FontFace("HG", `url(${staticFile("hg.woff2")})`, { weight: "100 900" }).load(),
]).then((fs) => { fs.forEach((f) => document.fonts.add(f)); continueRender(handle); });

const ease = Easing.bezier(0.2, 0.7, 0.2, 1);
// Fade and rise in at frame `at`.
const useIn = (at: number, dur = 16) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [at, at + dur], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });
  return { opacity: p, transform: `translateY(${(1 - p) * 30}px)` };
};
const serif: React.CSSProperties = { fontFamily: "YS", fontWeight: 400, lineHeight: 1.06, margin: 0 };
const sans: React.CSSProperties = { fontFamily: "HG", margin: 0 };

const Brand: React.FC<{ dark?: boolean }> = ({ dark }) => (
  <div style={{ position: "absolute", left: 80, top: 72, display: "flex", alignItems: "center", gap: 14, ...sans, fontSize: 28, fontWeight: 600, color: dark ? C.biscuit : C.esp }}>
    <Img src={staticFile(dark ? "symbol-reversed.svg" : "symbol-colour.svg")} style={{ height: 40 }} />
    Kaothar Oladosu
  </div>
);
const Tag: React.FC<{ text: string }> = ({ text }) => (
  <p style={{ position: "absolute", right: 80, top: 80, ...sans, fontSize: 24, color: C.caramel }}>{text}</p>
);
const Bubble: React.FC<{ text: React.ReactNode; me?: boolean; style?: React.CSSProperties }> = ({ text, me, style }) => (
  <div style={{ maxWidth: 760, padding: "30px 36px", borderRadius: 36, borderBottomLeftRadius: me ? 36 : 8, borderBottomRightRadius: me ? 8 : 36, background: me ? C.zest : C.raised, color: C.esp, ...sans, fontSize: 38, lineHeight: 1.35, ...style }}>{text}</div>
);
const Row: React.FC<{ at: number; time: string; text: React.ReactNode; dim?: boolean }> = ({ at, time, text, dim }) => (
  <div style={{ display: "flex", gap: 36, alignItems: "baseline", padding: "26px 0", borderTop: `2px solid ${C.esp2}`, ...useIn(at) }}>
    <span style={{ ...serif, fontSize: 50, color: dim ? C.caramel : C.zest, minWidth: 210 }}>{time}</span>
    <span style={{ ...sans, fontSize: 38, lineHeight: 1.3, color: C.biscuit }}>{text}</span>
  </div>
);

// Scene 1: the clock
const S1: React.FC = () => (
  <AbsoluteFill style={{ background: C.esp }}>
    <Brand dark />
    <div style={{ position: "absolute", left: 80, right: 80, top: 400 }}>
      <p style={{ ...serif, fontSize: 220, color: C.zest, ...useIn(4, 20) }}>2:07 am</p>
      <p style={{ ...sans, fontSize: 48, lineHeight: 1.3, color: C.biscuit, marginTop: 40, ...useIn(26) }}>A customer finds your page and sends a message.</p>
    </div>
  </AbsoluteFill>
);
// Scene 2: the DM
const S2: React.FC = () => (
  <AbsoluteFill style={{ background: C.esp }}>
    <Brand dark />
    <div style={{ position: "absolute", left: 80, right: 80, top: 360 }}>
      <p style={{ ...sans, fontSize: 30, color: C.caramel, ...useIn(0) }}>New message, 2:07 am</p>
      <div style={{ marginTop: 24, ...useIn(10, 18) }}><Bubble text={"Hi! How much is this, and can I book for Saturday?"} /></div>
      <p style={{ ...serif, fontSize: 72, color: C.biscuit, marginTop: 120, ...useIn(55) }}>What happens next decides if you get this customer.</p>
    </div>
  </AbsoluteFill>
);
// Scene 3: without a system
const S3: React.FC = () => (
  <AbsoluteFill style={{ background: C.esp }}>
    <Brand dark /><Tag text="Example" />
    <div style={{ position: "absolute", left: 80, right: 80, top: 230 }}>
      <p style={{ ...serif, fontSize: 84, color: C.biscuit, ...useIn(0) }}>Without a system</p>
      <div style={{ marginTop: 50 }}>
        <Row at={25} time="2:07 am" text="Message arrives. You're asleep." dim />
        <Row at={70} time="9:40 am" text="You see it between other jobs." dim />
        <Row at={115} time="11:15 am" text="You reply with prices and times." dim />
      </div>
      <p style={{ ...serif, fontSize: 64, color: C.zest, marginTop: 70, ...useIn(165) }}>They've already booked with someone who answered first.</p>
    </div>
  </AbsoluteFill>
);
// Scene 4: with one automation
const S4: React.FC = () => (
  <AbsoluteFill style={{ background: C.biscuit }}>
    <Brand /><Tag text="Example" />
    <div style={{ position: "absolute", left: 80, right: 80, top: 210 }}>
      <p style={{ ...serif, fontSize: 84, color: C.esp, ...useIn(0) }}>With one automation</p>
      <div style={{ marginTop: 44, display: "flex", flexDirection: "column", gap: 22 }}>
        <div style={{ ...useIn(25) }}><p style={{ ...sans, fontSize: 26, color: C.milk, marginBottom: 10 }}>2:07 am</p><Bubble text={"Hi! How much is this, and can I book for Saturday?"} style={{ background: C.raised, border: `2px solid ${C.line}` }} /></div>
        <div style={{ alignSelf: "flex-end", textAlign: "right", ...useIn(70) }}><p style={{ ...sans, fontSize: 26, color: C.milk, marginBottom: 10 }}>2:08 am, instant reply</p>
          <Bubble me text={<>Hi, thanks for messaging! Prices are in this list. Saturday has 10am and 2pm free. <b style={{ fontWeight: 700, textDecoration: "underline" }}>Book here</b></>} style={{ textAlign: "left" }} /></div>
        <div style={{ ...useIn(150) }}><p style={{ ...sans, fontSize: 26, color: C.milk, marginBottom: 10 }}>2:11 am</p>
          <div style={{ display: "inline-flex", alignItems: "center", gap: 18, padding: "22px 34px", borderRadius: 999, background: C.esp, color: C.biscuit, ...sans, fontSize: 36, fontWeight: 600 }}><span style={{ width: 22, height: 22, borderRadius: "50%", background: C.zest }} />Booked: Saturday, 10am</div></div>
      </div>
      <p style={{ ...serif, fontSize: 64, color: C.esp, marginTop: 60, ...useIn(205) }}>You wake up to a confirmed booking.</p>
    </div>
  </AbsoluteFill>
);
// Scene 5: the point
const S5: React.FC = () => (
  <AbsoluteFill style={{ background: C.esp }}>
    <Brand dark />
    <div style={{ position: "absolute", left: 80, right: 80, top: 380 }}>
      <p style={{ ...serif, fontSize: 92, color: C.biscuit, ...useIn(0) }}>Same customer.</p>
      <p style={{ ...serif, fontSize: 92, color: C.biscuit, ...useIn(14) }}>Same business.</p>
      <p style={{ ...serif, fontSize: 92, color: C.zest, marginTop: 30, ...useIn(32) }}>Whoever answers first usually wins.</p>
    </div>
  </AbsoluteFill>
);
// Scene 6: end card with the loop drawing itself
const S6: React.FC = () => {
  const f = useCurrentFrame();
  const draw = interpolate(f, [0, 36], [100, 0], { extrapolateRight: "clamp", easing: ease });
  const dot = interpolate(f, [30, 42], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: C.esp }}>
      <div style={{ position: "absolute", left: 340, top: 230, width: 400, height: 400 }}>
        <Img src={staticFile("kaothar-white-wall.jpg")} style={{ position: "absolute", inset: "7%", width: "86%", height: "86%", borderRadius: "50%", objectFit: "cover", objectPosition: "50% 30%", opacity: interpolate(f, [6, 24], [0, 1], { extrapolateRight: "clamp" }) }} />
        <svg viewBox="0 0 100 100" style={{ position: "absolute", inset: 0, overflow: "visible" }}>
          <path d={RING} fill="none" stroke={C.caramel} strokeWidth={2.2} strokeLinecap="round" pathLength={100} strokeDasharray={100} strokeDashoffset={draw} />
          <circle cx={83.94} cy={16.06} r={3.2 * dot} fill={C.zest} />
        </svg>
      </div>
      <div style={{ position: "absolute", left: 80, right: 80, top: 720, textAlign: "center" }}>
        <p style={{ ...serif, fontSize: 70, color: C.biscuit, ...useIn(30) }}>Marketing that gets you noticed. AI that does the busywork.</p>
        <p style={{ ...sans, fontSize: 36, color: C.caramel, marginTop: 40, ...useIn(50) }}>Kaothar Oladosu</p>
        <div style={{ display: "inline-block", marginTop: 40, padding: "24px 44px", borderRadius: 999, background: C.zest, color: C.esp, ...sans, fontSize: 34, fontWeight: 600, ...useIn(62) }}>Book a call: link in the post</div>
      </div>
    </AbsoluteFill>
  );
};

// Cross-fade wrapper so scenes don't hard-cut.
const Fade: React.FC<{ len: number; children: React.ReactNode }> = ({ len, children }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 8, len - 8, len], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>;
};
const scenes: [number, number, React.FC][] = [[0, 105, S1], [105, 135, S2], [240, 240, S3], [480, 300, S4], [780, 90, S5], [870, 120, S6]];
export const DmVideo: React.FC = () => (
  <AbsoluteFill style={{ background: C.esp }}>
    {scenes.map(([from, len, S], i) => (
      <Sequence key={i} from={from} durationInFrames={len}><Fade len={i === scenes.length - 1 ? len + 20 : len}><S /></Fade></Sequence>
    ))}
  </AbsoluteFill>
);
