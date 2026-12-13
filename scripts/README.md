# Scripts

Real code from the worked example. Swap in the new client's tokens, fonts, photos and copy.

| Folder | What it builds | Run |
|---|---|---|
| `post-builder/` | Every LinkedIn image: single posts (`singles.py`), carousels to PDF (`carousel.py`, `batch2.py` + `batch2_copy.py`), the Featured images (`featured.py` tall, `featured_wide.py` 1200x628), the client posting guide (`guide.py`). All share `design.py` (tokens, fonts, ring device, headless-Chrome screenshot). | `pip install pillow` then `BRAND_DIR=~/client-brand BRAND_NAME="Jane Doe" python3 featured_wide.py` |
| `video-studio/` | The Remotion video (`DmVideo.tsx` scenes, `DmFootage.tsx` stock-footage cut), 1080x1350, 30 fps. | `npm i` then `npm run dev` (preview) and `npx remotion render DmVideo out/video.mp4 --codec=h264` |
| `website/` | The Astro one-page personal site: components, global CSS tokens, config.ts for links, OG image, JSON-LD, sitemap, 404. Photos and videos removed, add yours to `src/assets` and `public/media`. | `npm i`, `npm run dev`, push to GitHub, import in Vercel |
| `ugc-video-toolkit/` | Talking-head pipeline used by the `ugc-video-editor` skill: Whisper transcription, word captions, branded reel render. | See its README; needs Python 3, ffmpeg, Node |

Requirements: macOS or Linux, Python 3.10+, Node 22+, Google Chrome (path set at the top of `design.py`).
