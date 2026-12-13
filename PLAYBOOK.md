# Premium LinkedIn Personal Brand Playbook

One file that rebuilds a premium personal brand from zero: positioning, logo, colours, fonts, website, LinkedIn profile, posts, carousels, videos, Featured section and the brand kit for AI tools. It is written from a real build, finished on 13 December 2026, for a freelance social media marketing and AI automation specialist. That build is called **the example client** throughout. Every rule, size, wording choice and gotcha below was used or hit during that build.

Use it as a checklist. Work top to bottom. Every `{{double braces}}` value is something you fill in for the new person.

> **What's in this repo next to this file:** `skills/` (every Claude Code skill used, install guide in `SKILLS.md`), `scripts/` (the real post, carousel, Featured, video and website code), `examples/` (all 10 real post captions, first comments and alt text, the brand brief, voice, profile copy and design system from the worked example), and `templates/`. Client photos, logos and videos are left out on purpose. Bring the new client's own.

---

## Contents

0. [How the build runs (the order matters)](#0-how-the-build-runs)
1. [Intake: what to collect from the client](#1-intake)
2. [Positioning and voice](#2-positioning-and-voice)
3. [Brand identity: logo, colours, type, devices, photos](#3-brand-identity)
4. [The brand brief for AI tools](#4-the-brand-brief-for-ai-tools)
5. [The personal website](#5-the-personal-website)
6. [The LinkedIn profile, section by section](#6-the-linkedin-profile-section-by-section)
7. [The Featured section (and the crop trap)](#7-the-featured-section)
8. [Content system: posts, carousels, videos](#8-content-system)
9. [Scheduling on LinkedIn (exact clicks and gotchas)](#9-scheduling-on-linkedin)
10. [Premium quality checklist](#10-premium-quality-checklist)
11. [Every skill and tool used, and what it did](#11-skills-and-tools)
12. [Code: the design engine and builders](#12-code)
13. [Copy-paste prompts for each phase](#13-prompts)
14. [Research notes: what X, Reddit, GitHub and 2026 guides add](#14-research-notes)
15. [Open source repos worth knowing](#15-open-source-repos)
16. [Things only the client can do](#16-things-only-the-client-can-do)

---

## 0. How the build runs

Do it in this order. Each step feeds the next: copy depends on positioning, the logo depends on the voice, and every design depends on the tokens.

| # | Phase | Output | Rough time |
|---|---|---|---|
| 1 | Intake | Filled questionnaire, 3+ photos, past posts | 1 call |
| 2 | Positioning and voice | One line, brand line, 4 positions, proof list, `voice.md` | 1–2 h |
| 3 | Logo | 3 concepts → client picks → full kit (SVG, favicon, app icons, usage guide) | 3–5 h |
| 4 | Colours, type, devices | `tokens.json`, design system guide | 1 h |
| 5 | Brand brief for AI | `00 BRAND BRIEF - read this first.md` + kit folder on Drive | 1 h |
| 6 | Website | Astro site on Vercel, one CTA, live URL | 1 day |
| 7 | LinkedIn cover | 1584×396 PNG | 1 h |
| 8 | LinkedIn profile | Headline, About, Experience, Skills, Services, Languages, Featured | 2–3 h |
| 9 | Content | 10 posts (images, carousels, 1 video), captions, first comments, alt text | 1–2 days |
| 10 | Schedule | 10 posts scheduled, 2 per week, same time | 1–2 h |
| 11 | QA | Run section 10 checklist on the live profile | 30 min |

**Every brand must look different.** The palette, fonts, ring device and layout in this file belong to ONE worked example. For each new client run the `brand-art-director` skill first: it sweeps 70+ inspiration archives, checks the brand log so no two clients share a look, and gives three distinct directions to choose from. Then use this playbook's process, specs and checklists with that client's own direction.

**Golden rules that made the example look premium:**
1. **One idea, one line, everywhere.** The same brand line sits on the cover, the headline, the website hero, the Featured image and the posts.
2. **One call to action, worded the same everywhere.** For example "Book a call": sentence case, no arrow, always the accent colour.
3. **Two fonts, five colours, one accent.** The accent covers 5–10% of any design.
4. **One signature device** (in the example: a photo inside a loop ring with one orange dot), repeated on every surface.
5. **Never invent anything.** No fake clients, results, testimonials or numbers. Unknown numbers stay as `{{number}}` and get flagged.
6. **Nothing goes live in the client's name without their OK.** Show the exact text first.

---

## 1. Intake

Send this before anything else. Ask for everything in one message.

```text
1. Your full name exactly as it should appear (spelling, capitals).
2. In one sentence: what do you do, and for whom?
3. What are the 2–3 services you actually sell? What do you NOT want to be known for?
4. Who are your 3 best-fit client types? (e.g. coaches, online stores, local shops)
5. Proof you're happy to show publicly: number of clients, years, industries, named
   clients (only with their permission), testimonials, before/after numbers.
6. Where are you based, and do you work remotely?
7. Tools you use every week.
8. 3–5 adjectives for how you want to come across.
9. 3 people/brands in your space you admire, and 3 you don't want to look like.
10. Any colours, fonts or logos you already have and want to keep?
11. 3+ good photos of you: one formal (headshot), one warm/colourful, one on a plain wall.
    Natural light, high resolution, face clearly visible.
12. Your booking link (Calendly, Cal.com), business email, domain (or the one you want).
13. 3 of your own past posts (any platform), so we can match your real voice.
14. Is the first call free? How long is it?
15. Languages you speak, and at what level.
16. LinkedIn login access, or will you click "Save"/"Schedule" yourself?
```

**Folder structure to create on day one:**
```text
{{client}}-brand/
  Brand Kit for AI/        # shareable kit: brief, logos, tokens, copy, samples
  logo/                    # concepts, final, renders, USAGE-GUIDE.md
  design-system/
  photos/                  # originals, never edited in place
  website/                 # PLAN.md, site/ (Astro), previews/
  linkedin/
    voice.md
    profile-copy.md
    cover/                 # linkedin-cover.svg/.png, options/
    featured/              # featured images + builders
    posts/_build/          # design.py and the post builders (section 12)
    posts/post-01-.../     # one folder per post
    video-studio/          # Remotion project
    "Posts 1 to 5"/        # delivery folders: design + caption + first comment + alt text
```

---

## 2. Positioning and voice

### 2.1 The five lines to write first

| Line | Example (from the build) | Template |
|---|---|---|
| **One line** | I help brands get seen on social media, then set up AI systems that follow up with every lead. | I help {{who}} {{outcome 1}}, then {{outcome 2}}. |
| **Brand line** | Marketing that gets you noticed. AI that does the busywork. | Two short parallel sentences, one per service. |
| **Logo tagline** | Marketing and AI | 2–4 words. |
| **The idea** | Getting seen is half the job; answering fast is the other half. | The belief that ties the services together. |
| **CTA** | Book a call. Supporting line: "Book a call and I'll tell you the first thing I'd fix." | One verb phrase. Never "DM me", "Learn more", "Contact me". |

### 2.2 Positions (content pillars)

Write 4 opinions the person holds. These become the post themes. In the example:
1. Getting seen is only half the job; the other half is answering fast.
2. Most enquiries go cold because nobody replied in time, not because people lost interest.
3. Automate the repetitive work; keep the parts that build trust human.
4. Start with the one automation where you lose the most customers, not five at once.

### 2.3 Proof rules

- Only use proof the client confirmed in writing (e.g. "70+ businesses since 2022").
- Third-party stats need a named source. Put the source in the first comment. Example: Harvard Business Review, "The Short Life of Online Sales Leads", Oldroyd, McElheran and Elkington, March 2011.
- Unconfirmed claims are off limits: "clients in the US", "award-winning", "most popular".

### 2.4 Voice

Build `voice.md` from the client's own past posts. Don't invent a voice.

```markdown
# voice.md: {{Name}}

## Who I am
- One sentence: ...
- Services: ...
- Writing for: ...

## How I sound
- Warm, plain, confident. Short sentences, one idea each. Contractions always.
- {{one personal quirk kept from their old posts, e.g. one emoji per post max}}
- No hype words: passionate, results-driven, leverage, unlock, game-changer,
  delve, seamless, robust, "in today's fast-paced world".
- No em dashes. No "Thoughts?" or "Agree?" closers. Max 3 hashtags at the end.

## Positions
1. ...

## Proof I can use
- ...

## Off limits
- No invented client names, results or numbers.
```

**Before/after table to include in every brief:**

| Instead of | Write |
|---|---|
| I am a results-driven digital marketing expert | You post every day and still feel invisible. I fix that. |
| Leverage AI to optimise your workflows | Let AI answer the DMs you don't have time for. |
| Contact me for more information | Book a call and I'll tell you the first thing I'd fix. |

---

## 3. Brand identity

### 3.0 Art direction first (new for every client)

Run `/brand-art-director` before the logo. It:
1. Mines the client's own world (industry objects, city, textiles, the offer's process, personality).
2. Reads `~/.claude/brand-direction-log.md`, so the new brand differs from every past one on at least 4 of 8 axes: ground, hue, display type, layout, shape, imagery, density, signature device.
3. Sweeps at least 6 inspiration sources from at least 4 categories: web galleries (Awwwards, SiteInspire, Godly, Httpster, Land-book, One Page Love), identity archives (Brand New, BP&O, Fonts In Use), colour tools, moodboards (Savee, Cosmos, Are.na), museums and archives (The Met, Rijksmuseum, Smithsonian, Letterform Archive) and top LinkedIn creators in the niche. It saves 8–12 references, each with "borrow / avoid".
4. Builds 3 far-apart directions from a vocabulary of 36 styles, from Broadsheet Calm and Control Room to Paper Forms and Textile Pattern. Each direction comes with a palette, free fonts, layout, signature device, imagery and sketches of the hero, cover, post and Featured image.
5. Runs the difference tests (name swap, AI default, subject, log, small size), then stops for the client to pick.

Everything below (logo, colours, type, devices) is then built **from the chosen direction**. The values shown are the example client's.


### 3.1 Logo process (the `logo-design` skill flow)

1. **Brief:** name, offer, audience, 3–5 adjectives, competitors, where it must work.
2. **List category clichés and ban them.** For marketing/AI that means rockets, robots, brains, circuit boards, upward arrows and megaphones.
3. **Write 8–12 one-sentence concepts.** Build only the strongest 3, and keep them different from each other.
4. **Draw in SVG, black first**, on a 256×256 viewBox. Use few anchors, exact angles and consistent stroke weights. Convert text to paths in the final version.
5. **Test:** 16/32/64 px, one colour, reversed, squint, mirror. Run a shelf test against competitors.
6. **Checkpoint:** show a greyscale concept sheet with one line per concept and a recommendation, then wait for the client to pick.
7. **Kit (only after a pick):**
   - colour version
   - horizontal, stacked and symbol-only lockups, with and without the tagline
   - a small-size cut for 32 px and below (thicker strokes, wider gaps)
   - mono, black, white and reversed versions
   - favicon.ico/svg, apple-touch-icon, icon-192/512, site.webmanifest
   - `USAGE-GUIDE.md`

**Example result, "the Loop":** a K and an O drawn as a loop, like an automation, with one live orange dot. The K and the loop stand for the person and their voice. The dot is the AI that keeps working on its own.

**Usage rules to copy into every guide:**
- **Clear space:** twice the dot's diameter on every side.
- **Minimum size:** lockup 120 px wide (30 mm in print); symbol 24 px (use the small cut below 32 px).
- **Backgrounds:** the light brand colour, white or the dark brand colour only. On a photo, put the logo on a solid panel.
- **Never:** recolour the accent, stretch, rotate, outline, add a shadow or gradient, or retype the name in another font.

### 3.2 Colour system

Five colours with jobs, plus a few UI shades. Example palette:

| Name | HEX | Job |
|---|---|---|
| Espresso | `#26160F` | Main brand colour: logo, text, dark sections |
| Milk chocolate | `#7A4A2E` | Supporting shapes, rings on light, secondary text |
| Orange zest | `#EE8A2A` | **Accent only:** the dot and the CTA button. 5–10% of any design |
| Caramel | `#C9A27A` | Rings and secondary text on dark |
| Biscuit | `#F3E8DA` | Main background (light-first brand) |
| UI: raised card on light | `#FBF6EF` | Cards |
| UI: raised card on dark | `#341F16` | Cards |
| UI: hairline on light / dark | `#E0CDB6` / `#4A3127` | Dividers |

**Contrast rules:**
- Dark on light and light on dark must pass WCAG AA at every size.
- Never set small text in the accent colour on the light background (2.2:1 fails).
- Text on an accent-filled button is always the dark colour.
- Use a dark background for about one design in four, for rhythm.

**How to choose a new palette:**
- Pick one dark brand colour, one light ground, one accent, and two supporting tones.
- Avoid the AI-default looks: cream with a terracotta accent, or near-black with acid green.
- Check every pair you will put text on.

### 3.3 Typography

- **Display font:** one characterful font for headlines only. The example uses Young Serif at weight 400, 64–88 px for the hero and 44 px for H1.
- **Text font:** one clean font for everything else. The example uses Hanken Grotesk: SemiBold 600 for names, titles and buttons; Regular 400 for body at 17–18 px, line height 1.6, about 66 characters per line.
- **Both free** (Google Fonts / Fontsource, OFL licence).
- **Rules:**
  - never more than 2 fonts
  - sentence case
  - left aligned
  - no ALL-CAPS labels
  - never colour or italicise one word of a headline to "accent" it
- **Process note:** show the client 3–4 cover options with different fonts before locking (the example tested Bodoni, Syne and Young Serif). Delete superseded fonts from every file afterwards.

### 3.4 Signature devices (what makes it recognisable)

1. **The dot:** one accent dot per layout. Use it as a bullet before the CTA, in a post corner, on the ring, or as the website loading state. One dot, never confetti.
2. **The loop frame:** the client's photo sits inside a circle framed by a thin ring. The ring has a gap and carries the dot, the same shape as the logo's O.
   - Ring colour: milk chocolate on light, caramel on dark, never the accent.
   - Used on the cover, the website hero, posts, video and the Featured image.
3. **The "How it works" loop:** four steps around a ring, used on the website and in posts.

### 3.5 Photography

- At least 3 photos:
  - **formal**, for the profile photo; the face fills about 60% of the circle
  - **colourful**, for the cover and hero; a background that matches the accent is gold, so keep it
  - **plain wall**, for the About section and posts; easy to cut out
- Warm natural light. No heavy filters, no black and white.
- **No stock photos of robots, laptops or handshakes.**
- Stock for post backgrounds: Unsplash (Unsplash License, commercial use, no attribution needed) and Mixkit video (free licence). Record each licence in the website plan.

---

## 4. The brand brief for AI tools

Create `Brand Kit for AI/00 BRAND BRIEF - read this first.md`. Upload the whole folder to a shared Google Drive folder. Anyone, or any AI tool (ChatGPT, Claude, Gemini, Canva AI, Lovable), gets this file before making anything.

**Sections, in this order:**
1. Who they are: name, what they do, who for, where, since when, allowed proof, background, tools, one line, brand line, tagline, the idea.
2. What they sell, written as outcomes, plus a "What they are NOT" line.
3. The one CTA (exact wording, button style, supporting line, banned alternatives).
4. Voice (do / don't / before-after table / positions).
5. Hard rules (never invent; unconfirmed claims; third-party stats with sources; approval).
6. Logo (meaning, which file where, rules).
7. Colours (table with HEX, RGB and job; UI shades; contrast rules; default look).
8. Typography (fonts, sizes, rules, superseded fonts).
9. Signature devices.
10. Photography (file → use table).
11. LinkedIn specs (headline, cover, post format).
12. Website (URL, stack, look).
13. Open items needing the client: booking link, business email, domain, testimonials, first-call details, package names, Featured, socials, trademark.

**Kit folder contents:**
```text
Brand Kit for AI/
  00 BRAND BRIEF - read this first.md
  logos/                 # every SVG variant + favicon set + LOGO-USAGE-GUIDE.md
  colours-and-type/      # tokens.json, design-system.json, design-system-guide.md
  copy/                  # voice.md, profile-copy.md, website-plan.md
  photos/
  linkedin/              # linkedin-cover.svg/.png
  samples/               # sample posts and website screenshots
```

---

## 5. The personal website

### 5.1 The job

One job: turn a visitor from LinkedIn, Instagram or a referral into a booked call. Everything else supports trust.

### 5.2 Stack (what the example used)

- **Astro** (static output) deployed on **Vercel**: fast, no server, and good image optimisation through `astro:assets` (AVIF/WebP).
- **Plain CSS** with the brand tokens as custom properties. No UI kit, so it can't look templated.
- **Fonts** self-hosted with Fontsource: `@fontsource/young-serif` and `@fontsource-variable/hanken-grotesk`.
- **One `config.ts`** holds every link, so one edit wires every CTA:

```ts
// src/config.ts: one place for every link on the site.
export const BOOKING_URL = ''; // e.g. 'https://calendly.com/{{handle}}/intro'
export const LINKEDIN_URL = 'https://www.linkedin.com/in/{{custom-url}}/';
export const EMAIL = '';       // e.g. 'hello@{{domain}}'
// Until the booking link exists, buttons open LinkedIn so nobody hits a dead end.
export const CTA_URL = BOOKING_URL || LINKEDIN_URL;
```

```bash
npm create astro@latest site -- --template minimal
cd site && npm i @fontsource/young-serif @fontsource-variable/hanken-grotesk
npm run dev
```

Deploy: push to GitHub, import the repo in Vercel, and it's live at `{{name}}.vercel.app`. Add the custom domain later and update every place the URL appears (section 10 has the list).

### 5.3 Page structure (one page, anchor nav)

1. **Header:** logo · Services · How it works · About · FAQ · [CTA]. Needs a real mobile menu.
2. **Hero:** brand line as H1, one sub line, CTA + "See how it works", photo in the loop frame, and a quiet proof row (70+ businesses · since 2022 · clients worldwide).
3. **Industries ticker:** a slow text band that can be paused.
4. **Two problems:** "Nobody's seeing you" / "You're doing everything by hand".
5. **Services:** two large editorial panels, each with a photo, what's included and the change the client gets. No grid of identical cards.
6. **Video band:** full-width muted loop behind one serif line. It plays only when in view and shows a still frame for reduced motion.
7. **How it works (the loop):** 4 numbered stops, numbered only because they are a real sequence.
8. **Who I work with:** 3 photo cards, each with "what we usually fix first".
9. **Numbers band:** real numbers only.
10. **Ways to work together:** 3 options, no prices ("quoted after a short call"). The client approves the names.
11. **Results / testimonials:** hidden until real quotes exist.
12. **About:** second photo, short story, tools as plain text.
13. **FAQ:** native `<details>`. Cover cost, timing, being on camera, platforms and working with an existing team.
14. **Final call:** a dark section with the loop and "Let's find the first thing to fix."
15. **Footer:** nav, LinkedIn, email, photo credits, © year.

**Also ship:** an OG share image (1200×630), JSON-LD (Person + ProfessionalService), `sitemap.xml`, `robots.txt`, a branded 404 page, and the favicon set.

### 5.4 The one bold idea + restraint

- Spend boldness in one place. In the example, the ring draws itself once on load and the dot settles into the gap. That is the only page-load animation.
- **Anti-template check** (run it before building):
  - no ALL-CAPS eyebrows
  - no identical rounded cards with grey shadows
  - no "01/02/03" unless the content really is a sequence
  - no accent-coloured single word in a headline
  - the accent appears only on the CTA and the dot

### 5.5 Quality floor

- Responsive from 360 px.
- Visible keyboard focus.
- `prefers-reduced-motion` respected (the ring appears already drawn).
- 4.5:1 text contrast.
- Alt text on photos.
- Lighthouse-friendly images.

Free open-source Astro starting points, if you want one: section 15.

---

## 6. The LinkedIn profile, section by section

> **Working method:** draft every field in `profile-copy.md` first. Show the client the exact text and get an OK, then paste it in. For automation, use a browser that's signed in as the **client**, never your own account. In the example, the user's Chrome was signed in as someone else, so the built-in browser pane was used instead.

### 6.1 Limits and specs

| Field | Limit / size | Notes |
|---|---|---|
| Headline | 220 characters | Shows in search, comments and invites. Keep the first ~60 characters strong for mobile. |
| About | 2,600 characters | Aim for 1,000–1,400. Only about the first 2 lines show before "see more". |
| Cover (banner) | 1584×396 px | Keep the left ~440 px free of text: the profile photo covers it, especially on mobile. |
| Profile photo | 400×400+ px | Face fills about 60%. |
| Featured image | **1200×628 (1.91:1)** | See section 7. Portrait images get centre-cropped. |
| Post image | 1080×1350 (4:5) | Takes up the most feed space on mobile. |
| Carousel | PDF, 1080×1350 pages | Upload as a "Document" and give it a title. |
| Video | 1080×1350 (4:5) or 1080×1920 (9:16), MP4 H.264/AAC | Captions burned in; it autoplays muted. |
| Services page description | 500 characters | |
| Services list | 10 max | From LinkedIn's fixed catalogue. |
| Experience description | 2,000 characters | |

### 6.2 Headline (formula used)

`{{Brand line}} | {{What they do}} for {{proof}} {{who}} | {{CTA}} at {{url}}`

Example (183 characters):
> Marketing that gets you noticed. AI that does the busywork. | Social media and AI automation for 70+ brands: professional, e-commerce and local | Book a call at {{domain}}

### 6.3 About

**Structure:**
1. The reader's problem in the first line.
2. What you fix (two sides).
3. Proof (number, years, client types, industries).
4. "What I can do for you" bullets, written as outcomes.
5. Tools as a plain list.
6. One CTA line with the URL.

**Example:**
```text
You post, run ads and answer DMs at midnight, and growth still feels slow.
I fix both sides: social media that brings the right people to you, and AI automations
that turn them into customers while you rest.

Since 2022 I've worked with more than 70 businesses: professional and personal brands,
online stores and local shops, across fashion, beauty, healthcare, digital products and more.

What I can do for you:
- Social media branding and content that people stop scrolling for and remember
- A marketing plan where every post leads somewhere: enquiries, bookings or sales
- AI automations for the work that eats your week: lead follow-up, DM and email replies,
  content workflows, onboarding new customers
- Email marketing that keeps selling when you're offline

Tools I use every week: Meta Ads, Canva, Klaviyo, Mailchimp, Make.com, Zapier, Shopify and AI agents.

If your brand is putting in the work but nobody's noticing, or you're buried in manual tasks,
book a call at {{url}} and I'll tell you the first thing I'd fix.
```

Don't list anything in Tools that contradicts the positioning. The example's About still lists "WordPress" while the brand brief says she isn't a web developer; consider removing it.

### 6.4 Cover (banner)

- **Layout:**
  - light ground
  - serif headline (the brand line)
  - photo in the loop frame on the right
  - accent CTA pill ("Book a call | {{url}}")
  - left 440 px clear for the profile photo
- **Process:** build it as SVG/HTML and export a PNG at 1584×396 (render at 2× for sharpness). Check it on desktop and mobile after uploading.
- **If the URL changes** (e.g. a domain bought later), the cover has to be re-rendered and re-uploaded. Text inside an image doesn't update itself.

### 6.5 Experience

- **Current self-employed role:**
  - title = the positioning ("Social Media Marketing and AI Automation Specialist")
  - type = Self-employed
  - Remote, with the real start date
- **Description:**
  - one line of scope with proof
  - a "What I do" list with 3–4 bullets that match the services exactly
  - industries
  - a CTA line
- Remove anything off-positioning. The example changed "• Shopify and WordPress websites and brand identity" to "• Brand identity: a consistent look and voice across every channel".
- **Turn OFF "Notify network"** before saving small edits. It's on by default and announces every change.

### 6.6 Skills (and the ordering trick)

- **Add 20+ skills** that match services and tools. Link each one to the current role. Example set added:
  - Content Strategy, Facebook Ads, Email Marketing, Marketing Automation
  - Make.com, Zapier, Klaviyo, MailChimp, Canva
  - Branding, Copywriting, Chatbots
  - plus the existing AI Automation, Social Media Marketing, Marketing Strategy, Lead Generation, E-Commerce, Digital Marketing
- **Ordering:** LinkedIn shows the **newest skills first** and has no reorder control. To put the top 3 first:
  1. Add all the other skills first.
  2. Check the top 3 have **no endorsements**. Deleting a skill loses its endorsements.
  3. Delete and re-add them in reverse order: #3 first, #1 last. Example order to aim for: Social Media Marketing, AI Automation, Marketing Strategy.
  4. Check with the client before deleting anything.
- **Field behaviour:** the "Add skill" field is a typeahead. Type, then pick the exact match from the list, or it won't save. "This skill is already on your profile" means it exists further down the paginated list.

### 6.7 Services page (LinkedIn Service Page)

- **Max 10 services, picked from LinkedIn's catalogue.** There is no "AI Automation" or "Marketing Automation" service, so put those in the description.
- **Example final list:**
  - Digital Marketing, Email Marketing, Lead Generation, Marketing Strategy, Social Media Marketing
  - Brand Marketing, Content Strategy, Advertising, Copywriting, Content Marketing
- **Removed:** SEO, Web Design, WordPress Design (off-positioning).
- **Description (500 max), example (447 characters):**
```text
I help professional brands, online stores and local businesses get noticed on social media,
then set up AI automations that take the manual work off their plate. 70+ businesses since 2022.

What I do: brand look and voice, content plans, posts and short videos, Meta ads, email
marketing, and AI automations in Make.com, Zapier and AI agents for lead follow-up, DM and
email replies and client onboarding.

Book a call at {{url}}
```
- **Also set:**
  - work location: city + "available to work remotely"
  - pricing: "Contact for pricing" until the client sets prices
  - media: add the Featured image here too
- **Reviews:** ask past clients to review. The page includes review invite credits; use them only with real clients.

### 6.8 Other sections

- **Languages:** add each language with an honest level (Elementary → Native or bilingual). Ask the client; never assume a second language.
- **Custom URL:** `linkedin.com/in/{{name}}`.
- **Contact info:** website (a working URL), email.
- **Location:** city/state, country.
- **Education, licences and certifications:** real ones only.
- **Verification:** the profile shows "Verify in 2 minutes". The client does this with their own ID.
- **Custom profile button:** a Premium Business feature. It links to the booking page.
- **Recommendations:** ask 3–5 past clients. A real recommendation beats any copy.

---

## 7. The Featured section

**This is the most-clicked part of the profile you fully control.** Recommended order:
1. **"What I do and who I work with" image:** a one-image summary.
2. **Website link:** title "{{Name}}: {{what they do}}", one-line description ending in the CTA. Its preview image comes from the site's OG image, so make that on-brand.
3. **Best performing post**, once posts are live. Scheduled posts can't be featured.
4. Optional: a case study PDF, lead magnet or newsletter.

### 7.1 The crop trap (learned the hard way)

LinkedIn shows Featured media as a **wide (about 1.91:1) centre crop**. The first version of the example was 1080×1350 portrait, so the thumbnail showed only the middle (the service boxes), not the photo, headline or logo. It didn't look premium until someone clicked.

**Fix:** design Featured images at **1200×628** so nothing is cropped:
- **Left half:** logo, photo in the loop frame, "Hi, I'm {{Name}}", a proof line, the brand line as a big serif headline, and the CTA pill + URL. This is what people see first.
- **Right half:**
  - two service cards (one light, one dark)
  - "Who I work with" (3 client types with examples)
  - a stats row (real numbers only)
  - industries + tools in small text
- Render at 2× (2400×1256) for sharpness.

### 7.2 Uploading (gotchas)

- **The order of clicks:**
  1. Featured → `+` → **Add an image**.
  2. The person picks the file (an agent can't pick local files in the system file dialog).
  3. Fill in the **title** (required) and the description.
  4. Click **Save**.
- **Wait for the save to finish.** A "Saving" toast shows while the upload processes. If you leave the page before it finishes, the upload is lost. Wait 20–30 seconds, then reload to confirm.
- **New items go to the top.** To replace an item, add the new one first, check it's showing, then delete the old one. That way Featured is never empty.
- **Example title and description:**
  - Title: `What I do and who I work with`
  - Description: `Social media marketing and AI automation for professional brands, online stores and local businesses. 70+ businesses since 2022. Book a call at {{url}}`

---

## 8. Content system

### 8.1 The plan (10 posts, 2 per week, same time)

Build each post around **one topic × one audience × one format**. Rotate all three. Example plan (posts 6–10):

| Post | Topic | For | Format | Hook |
|---|---|---|---|---|
| 6 | Branding: a profile people understand at a glance | Professional brands | Carousel, 7 pages | Would a stranger know what you do before they scroll away? |
| 7 | Content plan + AI content workflows | Local businesses | Single image (diagram) | You don't need a new idea every day. You need one good question. |
| 8 | Email: abandoned cart flow | Online stores | Carousel, 6 pages | About 7 in 10 online shopping carts are left behind before checkout. (source in first comment) |
| 9 | Meta ads: Boost vs Ads Manager | Local + online stores | Single image (comparison) | The Boost button isn't a bad button. It's just not a strategy. |
| 10 | AI automation: client onboarding | Coaches, service businesses | Single image (photo + timeline) | A client says yes. Then they wait two days to hear from you. |

Posts 1–5 included:
- a comeback post
- "5 follow-ups you can stop doing by hand" (9-page carousel)
- the 42-hours stat post (sourced)
- **the "2am DM" video**
- AI vs human

**Rhythm:**
- 2 posts a week (e.g. Tue/Thu)
- same time, 8:30 am local
- a dark-ground design about one in four

### 8.2 Every post folder contains

```text
Post N - {{Day DD Mon}}/
  {{design}}.png | carousel.pdf | video.mp4 (+ cover-thumbnail.png)
  caption.txt         # the post text, exactly as it will be pasted
  first-comment.txt   # links + sources go here, never in the post body
  alt-text.txt        # for the image/document
```

Plus `00 Plan - posts X to Y.md`, an overview contact sheet (.jpg), and a posting guide PDF for the client.

### 8.3 Writing each post (the `li-post` + `li-human` flow)

1. Read `voice.md` and the hook formulas.
2. Write **3 hooks** with different formulas, pick one, and say why.
3. **Shape:**
   - Line 1 is the hook, alone, under about 140 characters.
   - Line 2 pays off line 1.
   - Short paragraphs with blank lines between them.
   - One turn line.
   - Close with **one** specific question **or** one instruction.
4. **Length:** 900–1,300 characters.
5. **No links in the body.** Put them in the first comment.
6. **Hashtags:** max 3, at the bottom.
7. **Humanise:** strip em dashes, hype words and the AI cadence, then score it.
8. **Never publish without a yes.**

### 8.4 Single image posts

- 1080×1350, rendered at 2× (2160×2700), plus a 1080×1350 downscale.
- Serif headline, sans body, small logo, one dot, generous margins (80 px).
- Real photos (the client's or licensed stock), never AI faces pretending to be clients.
- **Layout bugs to check every time:**
  - overlapping elements (the "vs" badge on top of headlines, rings cutting through text)
  - text running past the canvas
  - the footer colliding with content

  Re-render and look at every image before delivering.

### 8.5 Carousels (document posts)

- **Slide 1** (cover): dark ground, big serif title, one promise line, "Swipe to see all N", slide counter `1 / N`.
- **Slide 2:** the problem / the turn.
- **Slides 3 to N-1:** one idea per slide, each with:
  - a photo strip
  - a numbered ring
  - a title
  - "What it does"
  - "Tools that can do it" chips
  - "Good for:" footer
- **Last slide:** recap + CTA (the client's photo in the loop + "Book a call").
- **Length:** 6–9 slides; one research source suggests up to 8–12.
- **Export:** PNGs → one PDF (`build_pdf` in section 12), plus a contact-sheet preview JPG.
- **Upload:** Document → pick the PDF → **type the document title** (it shows on the carousel) → Done. If it shows "0 pages" while uploading, wait; it processes.

### 8.6 Video (Remotion)

The example video is "2am DM", 1080×1350, 30 fps, 33 s. It tells a story in scenes:
1. The clock: "2:07 am".
2. A DM arrives.
3. "Without a system": a timeline where the reply comes too late.
4. "With one automation": an instant reply.
5. The lesson.
6. CTA with the photo in the loop.

**How it was built:**
- **Project:** a Remotion project (`video-studio/`) with brand fonts loaded via `FontFace` + `delayRender`, plus logo SVGs, a photo and `music.mp3` in `public/`.
- **Components:**
  - `Brand` (logo row)
  - `Tag` ("Example" label, so it's clear the scenario is illustrative)
  - `Bubble` (chat bubble)
  - `Row` (timeline row)
  - a `useIn(at)` fade-and-rise helper with a bezier easing
- **Two exports:** **silent** (captions carry everything; LinkedIn autoplays muted) and **with music**.
- **Cover thumbnail PNG:** a separate frame to upload as the video thumbnail.
- **Rules:**
  - The first 3 seconds must make sense without sound and show movement.
  - Burn the text in.
  - Keep it under 90 s (30–60 s is ideal).
  - MP4 H.264 + AAC.

```bash
npx create-video@latest video-studio   # Remotion
cd video-studio && npm run dev         # Remotion Studio preview
npx remotion render DmVideo out/post-04-silent.mp4 --codec=h264
```

For talking-head/UGC clips (filmed by the client), use **ghost-editor**, and for animated branded posts use **remotion-motion-graphics** (install steps in `SKILLS.md`). The manual fallback is a captioning pipeline: Whisper transcription → word-level captions → branded lower thirds (see `remotion-dev/template-tiktok` in section 15).

---

## 9. Scheduling on LinkedIn

**Steps (web, as the client):**
1. Home → **Start a post**.
2. Paste the caption. Synthetic paste into the `.ProseMirror` editor keeps line breaks; typing loses them.
3. **Attach:**
   - **Image:** the "Media" button → the person picks the file → Next.
   - **Carousel:** "Expand content types" (`+`) → **Document** → pick the PDF → type the document title → Done.
   - **Video:** Media → pick the MP4 → set the thumbnail.
4. **Clock icon** → date (select the field, type `mm/dd/yyyy`) → time (set the field to e.g. `8:30 AM` and **pick the matching menu item**) → **Next/Confirm** → **Schedule**.
5. Check the **Scheduled** list (it paginates with "Load more") shows every post with the right date and time.

**Gotchas hit in the example:**
- **Pressing Escape** inside the composer triggers "Save this post as a draft?". Use Dismiss, not Escape.
- **Typing a time** appends to the existing value ("5:15 PM8:30 AM"). Set the field value directly, then choose the menu item.
- **LinkedIn auto-adds link previews** (e.g. a make.com card) if the caption contains a domain. That hides the Media button; dismiss the preview first. Better still, keep links out of the caption.
- **Clicking "…" on a scheduled post** opens it in edit mode. Leave with "Discard changes" if you didn't mean to edit.
- **First comments can't be scheduled.** The client posts `first-comment.txt` right after each post goes live. Put that in their posting guide.
- **Alt text:** add it in the image editor before scheduling if possible. Otherwise keep `alt-text.txt` for when the post is edited.

**After posting:**
- Reply to every comment within the first hour.
- Comment thoughtfully on 5–10 ideal-client posts a day.

---

## 10. Premium quality checklist

Run this on the **live** profile at the end.

**Consistency**
- [ ] The same brand line appears on the cover, the headline, the website hero and the Featured image.
- [ ] The same CTA wording appears everywhere ("Book a call") and points to one working URL.
- [ ] **Every URL works.** Check the domain resolves (`curl -I https://{{domain}}`). A dead domain was found in 4 places in the example: the headline, the About, the experience entry and the cover image.
- [ ] When the domain changes, update: headline, About, experience, Services description, Featured descriptions, website link item, cover image, website `config.ts`, OG image, brand brief, posts' first comments.

**Profile**
- [ ] Profile photo: face fills about 60%, natural light, on-brand background.
- [ ] Cover is 1584×396 with the left 440 px clear, and checked on mobile.
- [ ] Headline is under 220 characters, with outcome + proof + CTA.
- [ ] The first 2 lines of the About hook the reader.
- [ ] Experience matches the positioning, with no off-brand bullets.
- [ ] 20+ skills, top 3 shown first.
- [ ] Services page: 10 on-brand services, 500-character description, nothing outdated ("certified", "5 years", "Tumblr").
- [ ] Featured: wide summary image first, then the website, then the best post.
- [ ] Languages, custom URL and contact info filled in.
- [ ] Verification, recommendations and reviews done or requested (client-only).

**Design**
- [ ] Two fonts, five colours, one accent at 5–10% of any design.
- [ ] One dot per layout, and the photo in the loop on the main surfaces.
- [ ] No overlaps, no cut-off text, AA contrast.
- [ ] Every image viewed at full size **and** at thumbnail size.

**Content**
- [ ] 10 posts scheduled at the same time of day.
- [ ] Every post has a first comment and alt text.
- [ ] No invented numbers or clients; third-party stats sourced in the first comment.

---

## 11. Skills and tools

**Install every skill in this repo:** `mkdir -p ~/.claude/skills && cp -R skills/* ~/.claude/skills/`. The full index, with sources and licences, is in `SKILLS.md`.

**Claude Code skills (in `~/.claude/skills/` or as plugins) and what each did in the build:**

| Skill | Used for |
|---|---|
| `premium-brand-builder` | Master run sheet: phases 0–16, gates, known gotchas; reads this playbook |
| `brand-art-director` | Unique look per client: inspiration sweep across 70+ archives, brand log, 36 style directions, 3 directions, difference tests |
| `brand-profile` | Durable brand record: who, audience, voice, what they won't say |
| `logo-design` | Brief → concepts → SVG build → tests → concept sheet → kit (`concept_sheet.py`, `svg_audit.py`, `preview_sheet.py`, `export_variants.py --web-icons`) |
| `frontend-design` | Website art direction: token plan, anti-template review, one bold idea, restraint |
| `ui-ux-pro-max` | Design-system search (palettes, type pairings, UX rules, accessibility checks) for the site |
| `li-profile` | Score the profile out of 100 and rewrite headline, About, Featured, experience and banner in fix-first order |
| `li-post` | Posts from raw ideas: 21 hook formulas, 3 hooks, one draft, a copy-ready block |
| `li-human` | Strip AI tells (em dashes, slop words, invisible characters) and score "human" |
| `li-carousel` / `carousel-writer` | Slide-by-slide carousel copy and the cover that earns the swipe |
| `li-plan` / `social-calendar` | Weekly plan and monthly calendar: what, when, for whom |
| `li-comment`, `li-reply`, `li-dm`, `li-inbox` | Engagement: comments on others' posts, replies, connection notes, inbox triage |
| `li-repurpose` | Turn one long asset into a week of posts |
| `li-audit` | Post-mortem on what worked once posts are live |
| `social-graphics`, `banner-design`, `quote-cards-and-text-graphics` | Platform sizes and layouts for covers and graphics |
| `remotion-*` (`create`, `render`, `captions`, `best-practices`) | The video studio and renders |
| `ugc-video-editor` | Captioned, branded vertical reels from the client's own clips |
| `humanizer` | Rewrite any text to remove AI writing patterns |
| `built-in-browser` | Driving LinkedIn in the Claude desktop browser pane (signed in as the client) |

**Other tools:**
- **Rendering:** Python 3 + Pillow, headless Google Chrome for HTML→PNG.
- **Video:** Remotion (React) for video.
- **Website:** Astro + Vercel, Fontsource fonts.
- **Hand-off:** Google Drive for the AI kit hand-off.
- **Media:** Unsplash and Mixkit for licensed stock.

**Memory rules that kept quality high** (save these in your assistant's memory):
- **Confirm first:** show the exact text and get an explicit OK before sending or publishing anything.
- **Advise honestly:** weigh client feedback and politely correct what's wrong.
- **Verify facts:** check every stat against its primary source; no invented personal claims.
- **Use the right browser:** never automate a browser signed in as someone else.

---

## 12. Code

Everything renders from HTML/CSS with headless Chrome, so designs are code, versionable and repeatable. Requirements: Python 3.10+, `pip install pillow`, Google Chrome. Fonts are loaded from the website's `node_modules` (Fontsource). Point `NM` at any folder with the `.woff2` files.

### 12.1 `design.py`: the shared design engine

```python
import os, subprocess, sys
from PIL import Image
B=os.path.expanduser('~/{{client}}-brand')
NM=B+'/website/site/node_modules'            # Fontsource fonts live here
A=B+'/website/site/src/assets'               # logos + photos
P=B+'/linkedin/posts'
CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
CSS=f"""
@font-face{{font-family:YS;src:url(file://{NM}/@fontsource/young-serif/files/young-serif-latin-400-normal.woff2)}}
@font-face{{font-family:HG;src:url(file://{NM}/@fontsource-variable/hanken-grotesk/files/hanken-grotesk-latin-wght-normal.woff2);font-weight:100 900}}
*{{box-sizing:border-box}} html,body{{margin:0}}
:root{{--biscuit:#F3E8DA;--raised:#FBF6EF;--esp:#26160F;--esp2:#341F16;--milk:#7A4A2E;--caramel:#C9A27A;--zest:#EE8A2A;--line:#E0CDB6}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:HG;color:var(--esp);background:var(--biscuit)}}
.dark{{background:var(--esp);color:var(--biscuit)}}
h1,h2,h3,.serif{{font-family:YS;font-weight:400;margin:0;line-height:1.06;letter-spacing:-.5px}}
p{{margin:0}}
.foot{{position:absolute;left:80px;right:80px;bottom:64px;display:flex;align-items:center;justify-content:space-between;font-size:26px}}
.brand{{display:flex;align-items:center;gap:16px;font-weight:600;font-size:28px}}
.brand img{{height:46px}}
"""
# The loop ring: an open circle with a gap, plus the accent dot (the logo's O).
RING='M 97.53 43.32 A 48 48 0 1 1 72.53 7.61'
def ring(stroke,dot='#EE8A2A',w=2.2,r=3.2):
    return f'<svg viewBox="0 0 100 100" style="position:absolute;inset:0;overflow:visible"><path d="{RING}" fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round"/><circle cx="83.94" cy="16.06" r="{r}" fill="{dot}"/></svg>'
def brand(dark=False):
    sym='symbol-reversed.svg' if dark else 'symbol-colour.svg'
    return f'<div class="brand"><img src="file://{A}/{sym}">{{Client Name}}</div>'
def page(body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
def shot(html_path,png_path,w=1080,h=1350):
    subprocess.run([CHROME,'--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',
        '--force-device-scale-factor=2',f'--window-size={w},{h}','--virtual-time-budget=3000',
        f'--screenshot={png_path}','file://'+html_path],stderr=subprocess.DEVNULL,timeout=90)
def render(folder,name,body):
    d=f'{P}/{folder}'; os.makedirs(d,exist_ok=True); hp=f'{d}/{name}.html'; open(hp,'w').write(page(body))
    big=f'{d}/{name}-2160x2700.png'; shot(hp,big)
    Image.open(big).convert('RGB').resize((1080,1350),Image.LANCZOS).save(f'{d}/{name}-1080x1350.png')
    print('rendered',folder,name)
```

**Photo in the loop (the signature device), reusable snippet:**
```python
def photo_loop(src, size=340, pos='50% 22%', stroke='#7A4A2E'):
    return f'''<div style="position:relative;width:{size}px;height:{size}px">
  <img src="file://{src}" style="position:absolute;inset:7%;width:86%;height:86%;border-radius:50%;object-fit:cover;object-position:{pos}">
  {ring(stroke)}</div>'''
```

### 12.2 Carousel → PDF

```python
from design import *
def build_pdf(folder, slides, pdfname):
    d=f'{P}/{folder}'; os.makedirs(d+'/slides',exist_ok=True); pngs=[]
    for i,b in enumerate(slides,1):
        hp=f'{d}/slides/slide-{i:02d}.html'; open(hp,'w').write(page(b))
        big=f'{d}/slides/slide-{i:02d}.png'; shot(hp,big); pngs.append(big)
    ims=[Image.open(p).convert('RGB') for p in pngs]
    ims[0].save(f'{d}/{pdfname}.pdf',save_all=True,append_images=ims[1:],resolution=200,quality=90)
    # contact sheet to review all slides at once
    n=len(ims); cols=min(n,4); rows=(n+cols-1)//cols
    sheet=Image.new('RGB',(cols*545+5,rows*685+5),'#F3E8DA')
    for i,im in enumerate(ims):
        sheet.paste(im.resize((540,675),Image.LANCZOS),(5+(i%cols)*545,5+(i//cols)*685))
    sheet.save(f'{d}/carousel-preview.jpg',quality=82)

def counter(i,n,dark=False):
    return f'<p style="position:absolute;right:80px;top:84px;font-size:24px;color:{"var(--caramel)" if dark else "var(--milk)"}">{i} / {n}</p>'
def logo_top(dark=False): return f'<div style="position:absolute;left:80px;top:72px">{brand(dark)}</div>'

# Cover slide pattern (dark, big serif, ring peeking in from the corner):
cover = f'''<div class="c dark">{logo_top(True)}{counter(1,9,True)}
 <div style="position:absolute;right:-250px;top:820px;width:720px;height:720px;transform:rotate(-90deg)">{ring('#C9A27A',w=1.4,r=2.8)}</div>
 <h1 style="position:absolute;left:80px;width:820px;top:330px;font-size:112px;line-height:1.02">{{Carousel title}}</h1>
 <p style="position:absolute;left:80px;width:540px;top:860px;font-size:38px;line-height:1.35;color:var(--caramel)">{{One promise line}}</p>
 <p style="position:absolute;left:80px;bottom:80px;font-size:28px">Swipe to see all 9</p></div>'''
```

### 12.3 Featured image, wide 1200×628 (the version that displays correctly)

```python
import sys; sys.path.insert(0,'.')
from design import *
from PIL import Image
OUT=B+'/linkedin/featured'; os.makedirs(OUT,exist_ok=True)
W,H=1200,628
def li(items,dark):
    c="#C9A27A" if dark else "#7A4A2E"
    return ''.join(f'<div style="display:flex;gap:10px;align-items:baseline;margin-top:7px"><span style="width:6px;height:6px;border-radius:50%;flex:none;background:{c};transform:translateY(-3px)"></span><span>{t}</span></div>' for t in items)
AUD=[('Professional brands','Coaches and consultants'),('Online stores','Shopify and Amazon sellers'),('Local businesses','Salons, clinics, shops')]
STATS=[('70+','businesses helped'),('Since 2022','marketing and automation'),('24/7','lead follow-up')]  # real numbers only
body=f'''<div class="c" style="width:{W}px;height:{H}px;display:flex">
<div style="width:560px;padding:44px 0 40px 56px;display:flex;flex-direction:column">
 {brand()}
 <div style="display:flex;align-items:center;gap:26px;margin-top:30px">
  <div style="position:relative;width:200px;height:200px;flex:none">
   <img src="file://{A}/{{photo}}.jpg" style="position:absolute;inset:7%;width:86%;height:86%;border-radius:50%;object-fit:cover;object-position:50% 22%">{ring('#7A4A2E')}</div>
  <div><p style="font-size:20px;color:var(--milk);font-weight:600">Hi, I'm {{First name}}.</p>
  <p style="font-size:18px;line-height:1.4;color:var(--milk);margin-top:8px">{{What they do}}. {{Proof}}.</p></div>
 </div>
 <h1 style="font-size:44px;margin-top:26px">{{Brand line}}</h1>
 <div style="margin-top:auto;display:flex;align-items:center;gap:22px">
  <span style="background:var(--zest);color:var(--esp);font-weight:700;font-size:19px;padding:11px 24px;border-radius:999px">Book a call</span>
  <span style="font-size:17px;font-weight:600">{{url}}</span></div>
</div>
<div style="flex:1;padding:40px 48px 36px 10px;display:flex;flex-direction:column;gap:14px">
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">
  <div style="padding:20px;border-radius:20px;background:var(--raised);border:1.5px solid var(--line)"><h3 style="font-size:26px">{{Service 1 name}}</h3><div style="font-size:15.5px;line-height:1.3">{li(['{{outcome}}','{{outcome}}','{{outcome}}','{{outcome}}','{{outcome}}'],False)}</div></div>
  <div style="padding:20px;border-radius:20px;background:var(--esp);color:var(--biscuit)"><h3 style="font-size:26px">{{Service 2 name}}</h3><div style="font-size:15.5px;line-height:1.3;color:#E8D9C6">{li(['{{outcome}}','{{outcome}}','{{outcome}}','{{outcome}}','{{outcome}}'],True)}</div></div>
 </div>
 <p style="font-size:15px;font-weight:600;color:var(--milk);margin-top:6px">Who I work with</p>
 <div style="display:flex;gap:14px;margin-top:-6px">'''+''.join(f'<div style="flex:1;padding-top:10px;border-top:2px solid var(--milk)"><div class="serif" style="font-size:19px">{a}</div><div style="font-size:14px;color:var(--milk);margin-top:3px">{b}</div></div>' for a,b in AUD)+'''</div>
 <div style="display:flex;margin-top:14px;border-top:1.5px solid var(--line);border-bottom:1.5px solid var(--line)">'''+''.join(f'<div style="flex:1;padding:12px 0;{"border-left:1.5px solid var(--line);padding-left:18px" if i else ""}"><div class="serif" style="font-size:28px">{a}</div><div style="font-size:13.5px;color:var(--milk);margin-top:2px">{b}</div></div>' for i,(a,b) in enumerate(STATS))+'''</div>
 <p style="font-size:13.5px;line-height:1.45;color:var(--milk);margin-top:auto">{{Industries}}. Tools: {{tools}}</p>
</div></div>'''
hp=OUT+'/featured-wide.html'; open(hp,'w').write(page(body))
big=OUT+'/featured-wide-2400x1256.png'; shot(hp,big,W,H)
Image.open(big).convert('RGB').resize((W,H),Image.LANCZOS).save(OUT+'/featured-wide-1200x628.png')
```
Upload the 2400×1256 file. It stays sharp on retina screens.

### 12.4 Cover 1584×396

Same engine: call `shot(html, png, 1584, 396)`. Layout rules are in 6.4. Keep the left 440 px empty.

### 12.5 Remotion video skeleton (brand-safe)

```tsx
// src/Root.tsx
import { Composition } from "remotion";
import { BrandVideo } from "./BrandVideo";
export const RemotionRoot = () => (
  <Composition id="BrandVideo" component={BrandVideo} durationInFrames={990} fps={30} width={1080} height={1350} />
);

// src/BrandVideo.tsx (fonts, tokens, fade-in helper, scenes via <Sequence>)
import { AbsoluteFill, Sequence, Img, staticFile, interpolate, useCurrentFrame, Easing, delayRender, continueRender } from "remotion";
const C = { biscuit: "#F3E8DA", raised: "#FBF6EF", esp: "#26160F", esp2: "#341F16", milk: "#7A4A2E", caramel: "#C9A27A", zest: "#EE8A2A" };
const handle = delayRender("fonts");
Promise.all([
  new FontFace("YS", `url(${staticFile("ys.woff2")})`).load(),
  new FontFace("HG", `url(${staticFile("hg.woff2")})`, { weight: "100 900" }).load(),
]).then((fs) => { fs.forEach((f) => document.fonts.add(f)); continueRender(handle); });
const ease = Easing.bezier(0.2, 0.7, 0.2, 1);
const useIn = (at: number, dur = 16) => {
  const p = interpolate(useCurrentFrame(), [at, at + dur], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });
  return { opacity: p, transform: `translateY(${(1 - p) * 30}px)` };
};
const Scene1 = () => (
  <AbsoluteFill style={{ background: C.esp }}>
    <p style={{ fontFamily: "YS", fontSize: 220, color: C.zest, margin: 0, position: "absolute", left: 80, top: 400, ...useIn(4, 20) }}>2:07 am</p>
  </AbsoluteFill>
);
export const BrandVideo = () => (
  <AbsoluteFill>
    <Sequence from={0} durationInFrames={120}><Scene1 /></Sequence>
    {/* more scenes ... last scene = photo in the loop + "Book a call" */}
  </AbsoluteFill>
);
```

---

## 13. Prompts

Paste these to Claude (or any assistant) together with the brand brief. Replace `{{...}}`.

**Positioning**
```text
Read the intake below. Write: one line (I help X do Y, then Z), a two-sentence brand line,
a 2–4 word tagline, the core idea, 4 positions they hold, and the proof they can use.
Never invent clients, results or numbers; leave {{number}} where unknown and flag it.
Then draft voice.md from their 3 past posts. Intake: ...
```

**Logo**
```text
Use the logo-design skill. Brief: {{name}}, {{what they do}}, audience {{...}},
adjectives {{...}}, competitors {{...}}. Ban the category clichés. Give 3 concepts as a
greyscale concept sheet with a recommendation, then stop and wait for my pick.
```

**Website**
```text
Use frontend-design. Build a one-page Astro site (static, Vercel) whose only job is booking
a call. Tokens: {{palette}}, fonts {{display}} + {{text}}, one signature device {{...}}.
Sections: (list from playbook 5.3). Plain CSS, Fontsource, config.ts for all links.
Run the anti-template check before building and report what you changed.
```

**LinkedIn profile**
```text
Use li-profile. Score the live profile, then rewrite headline (≤220), About (~1,250 chars),
experience, skills list, Services description (≤500), and Featured plan, in fix-first order.
Show me every exact text before anything is saved.
```

**Posts**
```text
Use li-post and li-human. Build a 10-post plan (topic × audience × format, rotating), then
draft each: 3 hooks, chosen hook + why, 900–1,300 chars, links only in the first comment,
max 3 hashtags, alt text. Designs: 1080×1350 with design.py; carousels as PDF; one Remotion video.
```

**Featured image**
```text
Make a 1200×628 Featured image (render 2×): left half = logo, photo in the loop, "Hi, I'm",
proof, brand line, CTA + URL; right half = 2 service cards, who I work with, stats (real),
industries + tools. Check it at thumbnail size before upload.
```

**QA**
```text
Open the live profile and run the playbook section 10 checklist. Report pass/fail per line
and fix what you can; list what only the client can do.
```

---

## 14. Research notes

Collected from 2026 guides, vendor blogs and open-source projects. Most numbers come from vendors and contradict each other, so treat them as **directional**. LinkedIn doesn't publish its ranking weights.

**What most sources agree on:**
- **Dwell time and real conversation beat likes.** LinkedIn's engineering blog describes dwell counted both in the feed (once half a post is visible) and after a click to expand. Hook in the first 2 lines so people expand.
- **Comments in the first hour matter.** The quality of a back-and-forth beats the count, so reply to every commenter fast. Weightings like "15× a like" are unverified.
- **Document carousels get strong engagement.** One analysis of 45M+ posts (Buffer, March 2026) reported a median 21.77% engagement for carousels against 3.18% for text-only posts. Others report much lower. Use 8–12 slides with one idea per slide.
- **Native video is growing.** Vertical video reaches non-followers. It autoplays **muted**, so the first 3 seconds need movement or a face plus burned-in captions. 30–60 s for awareness, under 90 s for feed. MP4 H.264/AAC, 1080p.
- **Avoid:** engagement pods, hashtag stuffing, automated comments and external links in the post body. Some say links are penalised by up to 60%; that figure comes from one vendor.
- **Profile:**
  - The headline should say outcome + audience, not "CEO at X", and match what you post about.
  - The About must hook in its first 2 lines (truncated).
  - The banner states the specialty + a CTA at 1584×396.
  - Featured = best proof first; 3 strong items beat 12 weak ones; refresh it when a post performs.
- **Commenting strategy (ghostwriter playbooks):**
  - Spend 30–60 minutes a day commenting on ideal clients' posts.
  - Structure each comment as affirmation → unique insight → open question.
  - Never pitch in someone else's comments.
- **Link previews and Featured images:** 1200×627/628 (1.91:1) is the safe size. Keep key content central and check the live preview after uploading. This matches what we found with the portrait image.
- **Verification and buttons:**
  - Personal verification is free (ID); the client does it.
  - A **custom profile button** needs Premium Business / Sales Navigator / Recruiter Lite.
  - A Premium Company Page adds a custom CTA button and "Request services".

**Reddit/X note:** the searches couldn't reach Reddit threads or X posts directly (results came back as blogs). The X/ghostwriter advice above comes from blog summaries of those playbooks. Worth a manual read: r/linkedin, r/freelance, r/socialmedia, and LinkedIn creators on X who share profile teardowns.

**Sources:**
- [LinkedIn Algorithm 2026: What 360Brew Changed (postiv.ai)](https://postiv.ai/blog/linkedin-algorithm-2026)
- [The LinkedIn Algorithm in 2026: What Changed (viralbrain.ai)](https://www.viralbrain.ai/blog/linkedin-algorithm-2026-what-changed)
- [New LinkedIn Algorithm 2026 (frontal.so)](https://frontal.so/blog/linkedin-algorithm)
- [LinkedIn Algorithm June 2026 (markanamedia.com)](https://markanamedia.com/blog/linkedin-algorithm-june-2026-update/)
- [LinkedIn Algorithm 2026: How the Feed Ranks Posts (postinstantly.com)](https://postinstantly.com/guides/linkedin-algorithm)
- [LinkedIn Profile Optimization: The Complete 2026 Guide (owlapply.com)](https://owlapply.com/en/blog/linkedin-profile-optimization)
- [How to Improve Your LinkedIn Profile in 2026 (expandi.io)](https://expandi.io/blog/improve-linkedin-profile-tips/)
- [20 LinkedIn profile tips for 2026 (resume.io)](https://resume.io/blog/linkedin-profile-tips)
- [2026 LinkedIn Profile Makeover (wahresume.com)](https://www.wahresume.com/blog/2026-linkedin-profile-makeover-headlines-about-featured-content)
- [The Complete LinkedIn Profile Optimization Checklist 2026 (commentrocket.com)](https://commentrocket.com/blog/the-complete-linkedin-profile-optimization-checklist-2026-edition)
- [LinkedIn Growth Strategy for Ghostwriters 2026 (commentrocket.com)](https://commentrocket.com/blog/linkedin-strategy-for-ghostwriters)
- [LinkedIn Profile Optimisation for Founders: 2026 Checklist (jennavi.co)](https://jennavi.co/insights/linkedin-profile-optimisation-for-founders.html)
- [LinkedIn Image and Video Size Guide 2026 (meetedgar.com)](https://meetedgar.com/blog/linkedin-size-guide)
- [LinkedIn Post Sizes Guide 2026 (socialpilot.co)](https://socialpilot.co/blog/linkedin-post-sizes-guide)
- [LinkedIn Video Caption & Subtitle Best Practices 2026 (opus.pro)](https://www.opus.pro/blog/linkedin-video-caption-subtitle-best-practices)
- [LinkedIn Video Posts: What Gets Reach in 2026 (ligosocial.com)](https://ligosocial.com/en/blog/linkedin-video-post-best-practices)
- [LinkedIn Video Size Guide (kapwing.com)](https://kapwing.com/resources/linkedin-video-size-guide-aspect-ratios-resolution-length-and-best-practices-3)
- [LinkedIn Help: Premium custom button](https://www.linkedin.com/help/learning/answer/a569234)
- [Premium Company Page (LinkedIn)](https://premium.linkedin.com/small-business/company-page)
- [Verified on LinkedIn launch (news.linkedin.com)](https://news.linkedin.com/2025/Verified_on_LinkedIn)
- [Build your freelancer brand on LinkedIn (wise.com)](https://wise.com/gb/blog/build-your-freelancer-brand)

---

## 15. Open source repos

Check stars, licence and recent commits before relying on any of these.

| Repo | What it's for |
|---|---|
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | Videos in React (what the example used) |
| [remotion-dev/template-tiktok](https://github.com/remotion-dev/template-tiktok) | Word-level captions with Whisper.cpp; adapt to 4:5 for LinkedIn |
| [floomhq/opencut](https://github.com/floomhq/opencut) | Remotion-based editor with Whisper captions (MIT) |
| [Remotion resources list](https://www.remotion.dev/docs/resources) | Community templates and caption helpers |
| [FranciscoMoretti/carousel-generator](https://awesome.ecosyste.ms/projects/github.com%2Ffranciscomoretti%2Fcarousel-generator) | Self-hosted LinkedIn carousel builder (Next.js, MIT) |
| [mearashadowfax/linkframe](https://awesome.ecosyste.ms/projects/github.com%2Fmearashadowfax%2Flinkframe) | LinkedIn banner/photo-frame maker (MIT) |
| [warpirate/linkedin-maxxing](https://awesome.ecosyste.ms/projects/github.com%2Fwarpirate%2Flinkedin-maxxing) | 17 Claude Code skills for LinkedIn growth (new, unproven) |
| [luua-club/awesome-personal-branding-tools](https://github.com/luua-club/awesome-personal-branding-tools) | Curated personal-branding tool list |
| [RyanFitzgerald/devportfolio](https://github.com/RyanFitzgerald/devportfolio) | Astro portfolio, single config file |
| [Starfolio (Astro theme)](https://astro.build/themes/details/starfolio/) | Astro v6 portfolio template (MIT) |
| [immois/astro-zen](https://vercel.com/templates/astro/astrozen) | Minimal accessible Astro portfolio |
| [manuelernestog/astrofy](https://github.com/manuelernestog/astrofy) | Astro + Tailwind portfolio |
| [amansanoj/brand](https://github.com/amansanoj/brand) | Example of a personal brand system as a repo (tokens, logos, fonts) |
| [dragoon0x/forge](https://dragoon0x.github.io/forge) | Generate a design system from one brand colour |
| [ajkendal/vibekit](https://awesome.ecosyste.ms/projects/github.com%2Fajkendal%2Fvibekit) | Brand colour/type tokens with a contrast checker |

**Tip:** templates are starting points. The example deliberately avoided UI kits so the site couldn't look templated. If you start from a theme, replace its tokens, fonts and card patterns with the brand system.

---

## 16. Things only the client can do

- Buy the domain, then update every URL (list in section 10).
- Verify their identity on LinkedIn.
- Provide the booking link (wire it into `config.ts`, the cover, the custom button and the Featured descriptions).
- Approve package names and the "ways to work together" options.
- Ask for real recommendations and Service Page reviews.
- Add real certifications.
- Confirm extra languages and levels.
- Post each first comment when its post goes live.
- Approve every text before it's published in their name.
- Commission a trademark search before registering the logo.

---

*Built from a real build finished on 13 December 2026. Update this file every time you learn something new on a client build. The gotchas sections (7.2, 9) are worth the most.*
