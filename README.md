# Premium LinkedIn Personal Brand Kit

Everything needed to take a freelancer or consultant from nothing to a premium personal brand:
- a positioning line and voice
- a logo and design system
- a one-page website on Vercel
- a fully optimised LinkedIn profile, including cover, headline, About, skills, Services page and a Featured image that doesn't crop badly
- 10 designed posts (images, PDF carousels, a Remotion video), each with a caption, first comment and alt text, scheduled on LinkedIn

It comes from a real client build, done with Claude Code.

## Start here

1. **Read [`PLAYBOOK.md`](PLAYBOOK.md).** It covers the whole process in order: what to collect, which skill to run, exact sizes and character limits, the clicks on LinkedIn, the gotchas, the quality checklist, copy-paste prompts and 2026 research notes with sources.
2. **Install the skills:**
   ```bash
   mkdir -p ~/.claude/skills && cp -R skills/* ~/.claude/skills/
   ```
   See [`SKILLS.md`](SKILLS.md) for what each one does and where it came from.
3. **Copy the voice template:**
   ```bash
   mkdir -p ~/.claude/linkedin && cp templates/voice.template.md ~/.claude/linkedin/voice.md
   ```
   Then fill it in for the new person.
4. **Build:** the code is in [`scripts/`](scripts/README.md). [`examples/`](examples) shows every real output for reference:
   - the brand brief, voice and profile copy
   - the design system and logo guide
   - all 10 captions, first comments and alt text
   - the posting guide

## The two skills to start with

- **`/premium-brand-builder`:** the master run sheet. It walks the whole build phase by phase and stops for approval at each gate.
- **`/brand-art-director`:** makes sure every brand looks different. It sweeps 70+ inspiration archives, checks a log of past brands, and gives three distinct directions for the client to pick from before any design starts.

## Finding clients once the profile is ready

- **`/li-leads`:** finds people who just posted about a moment when they need what you sell. It works for any LinkedIn profile: fill in one setup sheet with your offer, and it builds the search phrases around it. Firecrawl searches public posts, so your own account is not used for searching, and you send every comment and invite yourself. Needs a Firecrawl account with credits.

## Order of work

```text
Intake -> Positioning + voice -> Art direction (3 unique directions) -> Logo -> Colours/type tokens -> Brand brief for AI
-> Website (Astro + Vercel) -> LinkedIn cover -> Profile (headline, About, experience,
skills, Services, languages, Featured) -> 10 posts (designs + captions) -> Schedule -> QA checklist
```

## Folder map

```text
PLAYBOOK.md        the full instructions (start here)
SKILLS.md          every skill: what it does, source, licence, install
skills/            the skills themselves (copy into ~/.claude/skills)
scripts/           post-builder (Python + headless Chrome), video-studio (Remotion),
                   website (Astro), ugc-video-toolkit (talking-head reels)
examples/brand/    brand brief, voice, profile copy, design system, tokens, logo usage guide
examples/posts/    10 posts: caption, first comment, alt text + the posting plan and guide
templates/         voice template, website plan
```

## Rules that made it premium

- **Every client gets their own look.** The palette, fonts and devices in `examples/` belong to one client. Never reuse them.
- **One line, everywhere.** The same brand line appears on the cover, headline, website hero, Featured image and posts.
- **One CTA, worded the same everywhere** (e.g. "Book a call").
- **Two fonts, five colours, one accent** used on only 5–10% of any design.
- **One signature device**, repeated on every surface.
- **Never invent clients, results or numbers.** Third-party stats get a source in the first comment.
- **Nothing gets published in the client's name without their OK** on the exact text.

## Not included

The client's photos, logo files, video footage and stock media are not included. Use the new client's own. Each third-party skill keeps its own licence file (see `SKILLS.md`).
