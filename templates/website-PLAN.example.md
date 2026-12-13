# kaotharoladosu.com: website plan

## Job of the site
One job: turn a visitor from LinkedIn, Instagram or a referral into a booked call. Everything else supports trust.
Audience: owners of professional/personal brands, e-commerce stores and local businesses who are either invisible online or buried in manual work.

## Stack
- **Astro** (static output) on **Vercel**: fast, no server to run, and good image optimisation for her photos.
- Plain CSS with brand tokens as custom properties (no UI kit, so it can't look templated).
- Fonts self-hosted with Fontsource: Young Serif (headlines), Hanken Grotesk (everything else).
- One config file holds the booking link, email and socials, so a single edit wires every "Book a call" button.

## Design tokens (from the brand guidelines)
| Token | Value | Role |
|---|---|---|
| biscuit | #F3E8DA | page background |
| espresso | #26160F | text, dark sections |
| milk-chocolate | #7A4A2E | secondary text, rings on light |
| caramel | #C9A27A | rings and secondary text on dark |
| zest | #EE8A2A | the dot and the Book a call button only |
Type: Young Serif display, clamp(44px → 88px) hero; Hanken Grotesk 17–18px body, line-height 1.6, max 66 characters a line. Left-aligned throughout.

## The one bold idea
**The loop.** Her photo sits inside the logo's O. On load, the ring draws itself once and the orange dot settles into the gap (the only page-load animation). Further down, "How it works" is the same loop, drawn large: four stops around the ring that show how marketing and AI feed each other. Everything else stays quiet.

## Page structure (one page, anchor nav)
1. **Header**: KO logo · Services · How it works · About · FAQ · [Book a call]
2. **Hero**: "Marketing that gets you noticed. AI that does the busywork." Sub line, Book a call + "See how it works". Photo in the loop, right.
3. **Proof line**: "70+ businesses since 2022" and the industries she has worked in, as one quiet line (no fake logo wall).
4. **Two problems**: "Nobody's seeing you" / "You're doing everything by hand". Two columns that set up the two services.
5. **Services**: Social media marketing and branding · AI automation. What's included, written as outcomes.
6. **How it works (the loop)**: 1 Get seen → 2 Start conversations → 3 AI follows up → 4 Customers come back, which feeds the next round of content. Numbered because it is a real sequence. Clicking a stop shows its detail.
7. **Who I work with**: professional and personal brands · e-commerce stores · local businesses. One line each on what changes for them.
8. **Results / testimonials**: built only from real quotes and numbers she provides. Hidden until then; nothing invented.
9. **About Kaothar**: white-wall photo, short story (independent since 2022, based in Osun State, works with clients worldwide), tools she uses.
10. **Working together**: Book a call → Audit → Plan and build → Grow and refine.
11. **FAQ**: native details/summary, keyboard friendly.
12. **Final call**: espresso section with the loop, "Let's find the first thing to fix." [Book a call]
13. **Footer**: logo, LinkedIn, email, © year.

## Checked against generic defaults (and changed)
- No ALL-CAPS eyebrow labels over sections; headings do the work.
- No grid of identical rounded cards with shadows; services are two wide editorial columns, with lines to separate them rather than boxes.
- Numbers only where there is a real order (the loop, the working-together steps).
- No accent-coloured single words in headlines.
- Orange is reserved for the dot and the button, so the eye always finds the action.

## Quality floor
Responsive from 360px up, visible keyboard focus, reduced-motion respected (ring appears already drawn), 4.5:1 text contrast, alt text on photos, Lighthouse-friendly images (AVIF/WebP via astro:assets).

## Needed from Kaothar
- Booking link (button placeholder until then)
- Business email for the footer
- 2–3 testimonials or results with numbers (for section 8)
- Is the first call free? How long is it?
- Instagram/other socials to link, if any

## v2: premium pass (2026-12-13)
New, in page order:
1. Header with a real mobile menu (v1 hid the nav on phones).
2. Hero unchanged in spirit; adds a quiet proof row (70+ businesses, since 2022, working with clients worldwide).
3. Industries ticker: a slow, pausable text band of the industries she has served.
4. Services rebuilt as two large editorial panels, each with a photo, what's included, and the change the client gets.
5. Video band: full-width muted loop (ring light filming beauty content) behind one Young Serif line. Plays only in view; still frame for reduced motion.
6. Who I work with: three photo cards (professional brand, online store, local business) with "what we usually fix first".
7. Numbers band, real numbers only: 70+, 4 years, 6 industries, 24/7 follow-up.
8. Ways to work together: Brand and content / Automation setup / The full loop. No prices: "quoted after a short call". Needs Kaothar's OK.
9. About with a second photo (black blazer) and tools as plain text.
10. FAQ expanded (cost, timing, being on camera, platforms, existing team).
11. Footer with nav, LinkedIn, photo credits.
Plus: OG share image, JSON-LD, sitemap, robots.txt, branded 404.

Media (free licences): Unsplash photos (Unsplash License, commercial use, no attribution required) in src/assets/stock; Mixkit video 50406 (Mixkit Stock Video Free License) in public/media.
