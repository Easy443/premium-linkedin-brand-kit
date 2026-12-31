# Skills index

Every Claude Code skill used (or useful) for this build. Install them all with:

```bash
mkdir -p ~/.claude/skills && cp -R skills/* ~/.claude/skills/
```

Also start the brand log: `cp skills/brand-art-director/templates/brand-direction-log.md ~/.claude/brand-direction-log.md`

Then type `/premium-brand-builder`, `/brand-art-director`, `/li-post`, `/li-profile`, `/logo-design` etc. in Claude Code, or just describe the task and Claude picks the skill.

Plugins that were also used but install from marketplaces (not copied here):
- **ui-ux-pro-max** – design-system search for the website: `npx skills add nextlevelbuilder/ui-ux-pro-max-skill -g -y`
- **find-skills** – discover more skills: browse https://skills.sh
- **built-in-browser** – comes with the Claude desktop app (drives LinkedIn in the in-app browser)
- **humanizer** – optional extra AI-pattern remover (li-human covers the same job)

| Skill | Used in the build for | What it does | Source / licence |
|---|---|---|---|
| `premium-brand-builder` | **Start here.** Runs the full build | Master run sheet: 16 phases, skills per phase, approval gates, known gotchas; bundles PLAYBOOK.md | written for this kit |
| `brand-art-director` | **Run before any design.** Unique look per client | Inspiration sweep across 70+ archives, brand direction log, 36 style directions, 3 distinct directions, difference tests | written for this kit |
| `banner-design` | LinkedIn cover options | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art direction options with optional generated or supplied visuals. Actions:… | nextlevelbuilder/ui-ux-pro-max-skill |
| `brand-profile` | Brand record before any content | Use FIRST, before any other social media skill, to load or create the brand profile — | local copy |
| `canvas-design` | Optional / related | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, design,… | anthropics/skills (Apache-2.0) |
| `carousel-writer` | Carousel copy | Use to write a carousel — a swipeable multi-slide post (Instagram carousel, LinkedIn | local copy |
| `design-and-templates` | Optional / related | The reusable on-brand template-SYSTEM skill -- build a brand kit + a small set of reusable templates so a | local copy |
| `frontend-design` | Website art direction | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices… | anthropics/skills (Apache-2.0) |
| `hue` | Optional / related | Meta-skill that generates new design language skills. Works on Claude Code and Codex. Use when the user says 'create a design skill', 'generate design language', 'new… | MIT, (c) 2026 Dominik Martin |
| `li-audit` | Optional / related | Post-mortem on what the user has already published - which posts actually | local copy |
| `li-carousel` | Carousel copy | Build a LinkedIn document post (carousel) - slide-by-slide copy, the cover | local copy |
| `li-comment` | Optional / related | Write comments on other people's LinkedIn posts that read as a person with an | local copy |
| `li-dm` | Optional / related | Write connection notes and DM follow-ups that get replies - the 200-character | local copy |
| `li-human` | Humanised every caption and profile text | Strip the machine fingerprint out of any draft - em dashes, AI slop words, | local copy |
| `li-leads` | Finding clients after the profile is ready | Find potential clients from public LinkedIn posts with Firecrawl, for any profile and any offer: setup sheet, search phrases, filters, comment and invite notes, a repeat checker and a phone-friendly list page | written for this kit |
| `li-inbox` | Optional / related | Triage the LinkedIn inbox - sort connection requests and DMs into leads, | local copy |
| `li-plan` | 10-post plan | Build the week on LinkedIn - what to post, when to post it, and who to engage | local copy |
| `li-post` | Every post caption | Write a LinkedIn post from a raw idea using 21 proven hook formulas, in the | local copy |
| `li-profile` | Scored and rewrote the profile | Score a LinkedIn profile out of 100 against a 12-part rubric and rewrite the | local copy |
| `li-reply` | Optional / related | Handle the replies under the user's own LinkedIn posts - draft answers to | local copy |
| `li-repurpose` | Optional / related | Turn one long asset - a YouTube video, podcast, newsletter, blog post, | local copy |
| `logo-design` | The logo, concepts to kit | Professional logo and brand-mark design, from brief to production files. Guides discovery and the design brief, concept generation, choosing a mark type (wordmark,… | local copy |
| `logo-designer` | Optional / related | Design and iterate on logos using SVG. Use this skill when the user asks to | local copy |
| `logo-generator` | Optional / related | Generate professional SVG logos and high-end showcase images. Use when the user wants to: (1) Create a logo or icon for their product/brand, (2) Generate logo design… | local copy |
| `pinterest-pin-design` | Optional / related | The Pinterest pin design skill -- the visual half that pairs with pinterest-seo's keyword layer. | local copy |
| `quote-cards-and-text-graphics` | Optional / related | The craft of turning a single quote, line, or stat into a designed typographic graphic — quote | local copy |
| `remotion-best-practices` | Video studio | Router for all Remotion skills | local copy |
| `remotion-captions` | Captions for talking-head video | Transcribing, displaying and animating captions | local copy |
| `remotion-create` | Video studio | Create a new Remotion video | local copy |
| `remotion-docs` | Optional / related | Search Remotion documentation | local copy |
| `remotion-elements` | Optional / related | Installs Elements, reusable video components such as titles, backgrounds, charts and caption styles, into a Remotion project with `npx remotion elements use`.… | local copy |
| `remotion-interactivity` | Optional / related | Structures Remotion markup so layers, timing and styles are editable in Remotion Studio. Use when writing a new composition or restructuring existing markup. | local copy |
| `remotion-markup` | Optional / related | Content, animation and effects best practices | local copy |
| `remotion-multimedia` | Optional / related | Interacting with Mediabunny | local copy |
| `remotion-render` | Rendering the video | Export a Remotion video, still image, or editable OpenTimelineIO timeline | local copy |
| `remotion-studio` | Optional / related | Preview a Remotion video | local copy |
| `remotion-upgrade` | Optional / related | Upgrade Remotion, and related packages | local copy |
| `social-calendar` | Posting calendar | Build a researched monthly social media content calendar (LinkedIn static posts, carousels, short video specs and more), audit a brand's social channels, or run… | local copy |
| `social-graphics` | Platform sizes for covers/graphics | Produce platform-correct social media graphics: pick the right dimensions and layout per platform, write the headline/body/CTA copy, build the generation prompt, and… | local copy |
| `svg-logo-designer` | Optional / related | Create professional SVG logos from descriptions and design specifications. Generates multiple logo variations with different layouts, styles, and concepts. Produces… | local copy |
| `theme-factory` | Optional / related | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/fonts… | anthropics/skills (Apache-2.0) |
| `threads-carousel` | Optional / related | Convert text posts into visual carousel images or presentations for Threads, Instagram, LinkedIn, TikTok, YouTube. | MIT, (c) 2026 Ilya Chernetskiy |
| `ugc-video-editor` | Talking-head reels | Edit raw UGC / talking-head / selfie clips into captioned, branded vertical reels using the local toolkit in ~/video-toolkit (auto-editor silence cutting,… | local copy |

## Video skills to add (install from their own repos)

These are open-source and actively maintained, so install them from source to stay up to date. They keep their own MIT licences.

| Skill | Best for | Install |
|---|---|---|
| **ghost-editor** ([kurbaitaev/ghost-editor](https://github.com/kurbaitaev/ghost-editor), 1.3k stars) | Raw talking-head clips to finished vertical reels: best takes, pause trimming, word-timed captions that avoid the face, B-roll, sound effects, music, 19 named styles with matching transitions | `git clone https://github.com/kurbaitaev/ghost-editor ~/.claude/skills/ghost-editor`, then follow its `docs/INSTALL.md`: Homebrew + `brew install ffmpeg node`, `pip install openai-whisper numpy opencv-python pillow google-genai`, `python3 scripts/library_restore.py`, and an optional free Gemini key. Mac with Apple silicon. |
| **remotion-motion-graphics** ([haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill), 1.8k stars) | Branded motion graphics and animated posts: spring easing, staggered entrances, grading, grain, 17 ready-made components (transitions, Ken Burns, counters, captions), render checks | `git clone https://github.com/haidrrrry/claude-remotion-skill /tmp/crs && cp -R /tmp/crs/remotion-motion-graphics ~/.claude/skills/` |

Worth knowing for bigger productions: [calesthio/OpenMontage](https://github.com/calesthio/OpenMontage) (87k stars, AGPL-3.0; full trailers and documentaries, can copy the pacing of a reference reel, some tools inside are paid) and [digitalsamba/claude-code-video-toolkit](https://github.com/digitalsamba/claude-code-video-toolkit) (3k stars, MIT; script to voiceover to music to render, needs a cloud GPU account).

**Which to use:** the client talking to camera → ghost-editor. Animated, branded, text-led posts (like the "2am DM" video) → remotion-motion-graphics plus the `remotion-*` skills.

**Notes**
- `logo-design` normally ships a library of 1,400+ real company logos for reference. It is **removed here** because those are other companies' trademarks; the skill still works, the `search_library.py` step just returns nothing. Re-install the full skill privately if you want the library.
- `social-graphics` and `logo-generator` can call FAL.ai for image generation; put your own key in an `.env` (never commit it). See `skills/logo-generator/.env.example`.
- Third-party skills keep their own LICENSE files. Check them before reusing commercially.
