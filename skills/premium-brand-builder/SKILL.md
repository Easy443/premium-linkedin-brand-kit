---
name: premium-brand-builder
description: Run the whole premium personal-brand build for a new client, from intake to a live website, an optimised LinkedIn profile and 10 scheduled posts, following PLAYBOOK.md. Use when the user says "build a brand for <name>", "new LinkedIn client", "do the full LinkedIn and website package", "start a personal brand", or asks what step comes next on a brand build. Orchestrates brand-art-director, logo-design, frontend-design, li-profile, li-post, li-human, li-carousel, li-plan and the remotion skills, with approval gates.
---

# premium-brand-builder

The full method is in `PLAYBOOK.md`, next to this file. Read the section for each phase before doing it. This file is the run sheet.

## Ground rules (every phase)

- **Every brand looks different.** Run `brand-art-director` before any visual work. Never reuse a previous client's palette, fonts or signature device. The playbook's worked example is one direction, not a default.
- **Never invent** clients, results, numbers or testimonials. Unknown values stay as `{{placeholders}}` and get flagged.
- **Show exact text and get an OK** before anything is saved, posted, scheduled or sent in the client's name.
- **Work as the client.** Use a browser signed in as the client. Never automate an account signed in as someone else. The user picks every file upload themselves.
- **Keep a status file.** Track progress in `<brand-folder>/STATUS.md`: a checkbox per phase plus open items for the client.

## Phases and gates

| # | Phase | Skills | Playbook section | Gate (stop and ask) |
|---|---|---|---|---|
| 0 | Set up the folder structure and STATUS.md | none | 1 | none |
| 1 | Intake questionnaire | none | 1 | Answers + 3 photos received |
| 2 | Positioning, brand line, CTA, positions, proof, voice.md | `brand-profile`, `li-human` | 2 | Client approves the lines |
| 3 | Art direction: inspiration sweep, 3 directions, moodboards | **`brand-art-director`** | 3, and this skill | Client picks a direction |
| 4 | Logo concepts, then kit | `logo-design` | 3.1 | Client picks a concept, then says yes to the kit |
| 5 | Tokens, design system guide, brand brief for AI, Drive kit | `ui-ux-pro-max` (optional) | 3.2–4 | none |
| 6 | Website (Astro + Vercel), one CTA, OG image, SEO basics | `frontend-design` | 5 | Client approves the preview before going live |
| 7 | LinkedIn cover 1584x396 (left 440 px clear) | `banner-design`, post builder | 6.4 | Client approves |
| 8 | Profile copy: headline, About, experience, skills list, Services, languages | `li-profile`, `li-human` | 6 | Client approves the exact text |
| 9 | Apply the profile in the browser, including Featured at 1200x628 | built-in browser | 6–7 | Exact text shown first; the user picks files |
| 10 | 10-post plan: topic × audience × format | `li-plan`, `social-calendar` | 8.1 | Client approves the plan |
| 11 | Captions, first comments, alt text | `li-post`, `li-human`, `li-carousel`, `carousel-writer` | 8.3 | Client approves each caption |
| 12 | Designs: singles, PDF carousels, one video | post builder, `remotion-*`, `ugc-video-editor` | 8.4–8.6 | Check every image at full and thumbnail size |
| 13 | Schedule on LinkedIn, same time, 2 per week | built-in browser | 9 | Show the schedule before confirming |
| 14 | QA on the live profile | `li-profile` re-score | 10 | Report pass/fail per line |
| 15 | Hand-off: posting guide PDF, open items for the client | none | 16 | none |
| 16 | Log the brand in `~/.claude/brand-direction-log.md` | `brand-art-director` | none | none |

## Things that go wrong (from the real build)

- **Featured image cropped:** portrait images are cropped to a wide centre strip. Use 1200x628.
- **Upload lost:** leaving the page while LinkedIn is still saving loses the upload. Wait 20–30 s, then reload to confirm.
- **Skills order:** the newest skill shows first and there's no reorder option. Add the top 3 last; deleting a skill loses its endorsements.
- **Notify network:** it's on by default when editing experience. Turn it off.
- **Scheduler time field:** typing appends to the existing value. Set the value, then pick the menu item.
- **Escape in the composer:** it opens "save as draft". Use Dismiss instead.
- **Links in a caption:** they add a preview card and lower reach. Put links in the first comment.
- **Dead domain:** check that every URL resolves before it goes on the cover, headline or About.
- **Layout overlaps:** check every render. Use flex layouts instead of absolute positioning for dense images.

## When the user asks "what's next?"

Read `STATUS.md`, name the next unchecked phase and its gate, and start it.
