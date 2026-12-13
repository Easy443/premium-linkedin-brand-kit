"""Write caption JSON and clip duration into the Remotion template.

Usage: python scripts/inject_captions.py <captions.json> <duration_seconds> <project_dir>
"""
import json
import math
import re
import sys

captions_path, duration_s, project = sys.argv[1], float(sys.argv[2]), sys.argv[3]
fps = 30

caps = json.load(open(captions_path))
body = "\n".join("            " + json.dumps(c) + "," for c in caps)

reel = f"{project}/src/UgcReel.tsx"
s = open(reel).read()
s, n = re.subn(
    r"(// captions:start\n).*?(\s*// captions:end)",
    lambda m: m.group(1) + body + m.group(2),
    s,
    flags=re.S,
)
if n != 1:
    sys.exit("captions markers not found in UgcReel.tsx")
open(reel, "w").write(s)

root = f"{project}/src/Root.tsx"
r = open(root).read()
frames = max(1, math.floor(duration_s * fps))
r, n = re.subn(
    r"(// duration:start\n\s*)durationInFrames=\{\d+\}",
    lambda m: m.group(1) + f"durationInFrames={{{frames}}}",
    r,
)
if n != 1:
    sys.exit("duration markers not found in Root.tsx")
open(root, "w").write(r)
print(f"injected {len(caps)} words, {frames} frames")
