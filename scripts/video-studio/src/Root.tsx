import { Composition } from "remotion";
import { DmVideo } from "./DmVideo";
import { DmFootage, FOOTAGE_FRAMES } from "./DmFootage";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="DmVideo" component={DmVideo} durationInFrames={990} fps={30} width={1080} height={1350} />
    <Composition id="DmFootage" component={DmFootage} durationInFrames={FOOTAGE_FRAMES} fps={30} width={1080} height={1350} />
  </>
);
