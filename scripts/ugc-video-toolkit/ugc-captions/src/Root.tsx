import { Composition, Folder } from "remotion";
import { UgcReel } from "./UgcReel";

export const RemotionRoot: React.FC = () => {
  return (
    <Folder name="UGC">
      <Composition
        id="UgcReel"
        component={UgcReel}
        // duration:start
        durationInFrames={330}
        // duration:end
        fps={30}
        width={1080}
        height={1920}
        defaultProps={{
          hook: "I tried every serum so you don't have to",
          ctaTitle: "Shop now",
          ctaSubtitle: "Link in bio",
          brandColor: "#e85d75",
        }}
      />
    </Folder>
  );
};
