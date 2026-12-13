---
name: brand-art-director
description: Give every personal brand its own look. Use BEFORE designing any logo, colour palette, website, LinkedIn cover, Featured image or post template for a new client, and whenever the user says "make it look different", "new direction", "moodboard", "inspiration", "art direction" or "style for this brand". Runs an inspiration sweep across 70+ archives (web galleries, identity archives, type, colour, museums, the client's own industry), checks the brand log so no two clients share a look, and produces three distinct directions with palette, type, layout, signature device and sketches. Stops for the user to pick.
---

# brand-art-director

Every client gets a look that comes from **their** world, not from the last client
and not from the AI default. A coach in Lagos, a Shopify jewellery seller and a
B2B automation consultant must never end up with the same cream background, the
same serif, the same ring around a photo.

The worked example in `PLAYBOOK.md` (biscuit and espresso, Young Serif, photo in a
loop ring) is **one** direction for **one** client. Never reuse it as a default.

## Inputs

- The intake answers and positioning (PLAYBOOK sections 1 and 2). If missing, ask
  for them in one batched message: what they sell, to whom, where, price level,
  3 to 5 adjectives, 3 admired and 3 disliked brands, existing colours, photos.
- The brand log: `~/.claude/brand-direction-log.md`. Create it from
  `templates/brand-direction-log.md` if it does not exist.

## The process

### 1. Mine the subject (raw material)

Write a short list of real things from the client's world. This is where unique
looks come from. Cover at least five of these:

- **Industry objects:** tools, packaging, receipts, forms, uniforms, signage,
  machines, ingredients, fabrics. (A bookkeeper: ledgers, stamps, carbon paper.
  A salon: combs, mirrors, appointment cards.)
- **Place and culture:** local architecture, street lettering, textiles, markets,
  landscape colours, music posters of the client's city. Use with respect; borrow
  structure and colour logic, never sacred or ownership-specific symbols.
- **The offer's process:** what it looks like when the work is done (a calendar
  filling up, a flow chart, a before/after, a thread of messages).
- **The client's personality:** how they dress, talk, what they collect, their
  photos' natural colours.
- **The audience's world:** what the buyer already trusts and reads.
- **Opposites:** what everyone in the category does, so you can step away from it.

### 2. Check the log

Read `~/.claude/brand-direction-log.md`. Each past brand is recorded on the eight
axes in `references/direction-axes.md`. The new direction must differ from **every**
logged brand on **at least four axes**, and must never repeat a past signature device
or the same primary colour + display font pair.

### 3. Inspiration sweep (actually look)

Open `references/inspiration-sources.md`. Pick at least **six sources from at least
four categories**, always including:
- one web gallery,
- one identity/type archive,
- one source from outside design (museum, archive, the client's industry, the place),
- one search of top LinkedIn creators in the client's niche.

Use the browser or web search to look at real pages. Save **8 to 12 references**,
each written as:

```
- <title> — <URL>
  borrow: <one specific thing: a layout move, a type pairing, a colour ratio, a crop>
  avoid:  <what would make it look copied or generic>
```

Never copy a reference whole. Take one idea from each and combine them.

### 4. Build three directions that are truly different

Use `references/style-directions.md` (36 named directions) as a starting vocabulary,
then twist each one with the raw material from step 1. The three directions must sit
far apart on the axes (for example one light editorial, one dark bold graphic, one
warm documentary). For each direction give:

1. **Name and one sentence** (the idea, from the client's world).
2. **Where it comes from:** 2 to 3 of the saved references plus the raw material.
3. **Palette:** 5 colours with HEX and jobs (ground, ink, support, support, accent),
   contrast checked (text pairs pass WCAG AA).
4. **Type:** display + text, both free (Google Fonts, Fontshare, Fontsource), with
   sizes and one rule that makes it ownable.
5. **Layout system:** grid, alignment, density, how sections change.
6. **Signature device:** one repeatable thing (a frame, a crop, a line, a stamp, a
   tab, a number style, a texture). It must come from the subject.
7. **Imagery:** photo direction or illustration style, with what to shoot.
8. **Motion:** the one moment (or none).
9. **Sketches (ASCII or quick HTML render):** website hero, LinkedIn cover
   1584x396 with the left 440 px clear, one single post 1080x1350, Featured
   1200x628.
10. **Risk:** one honest weakness.

### 5. Run the difference tests

For each direction answer in one line each:
- **Name swap:** hide the name. Could this be a competitor's page? If yes, push.
- **AI default:** is it cream + serif + terracotta, near-black + acid green,
  identical rounded cards, ALL-CAPS eyebrows, one accent word in the headline?
  If yes, change that part.
- **Subject:** can you point to the thing in the client's world it came from?
- **Log:** at least four axes different from every past brand?
- **Small size:** does the device and palette survive as a 400 px LinkedIn avatar
  ring and a 1584x396 banner on mobile?

### 6. Present and stop

Render a one-page moodboard per direction (HTML to PNG with `scripts/post-builder/design.py`
`shot()`, or an HTML artifact): references strip, palette, type specimen, the
four sketches. Show all three side by side with a recommendation and **wait for
the user to pick or mix**. Do not build the logo, site or posts before that.

### 7. Lock it

After the pick:
- write `tokens.json` (colours, fonts, sizes, radii, spacing) and a one-page
  `ART-DIRECTION.md` for the brand folder (idea, references, do/don't, device rules);
- append the brand to `~/.claude/brand-direction-log.md` with its eight axis values;
- hand over to `logo-design`, `frontend-design` and the post builder with these tokens.

## Rules

- No direction is "safe premium by default". Premium comes from restraint,
  consistency and craft, not from one fixed aesthetic.
- Different does not mean loud. A quiet direction is fine if it is quiet in its own way.
- Fonts must be free for commercial use; say which licence (OFL, ITF FFL).
- Never use another brand's logo, mascot, or trademarked pattern as a "reference to copy".
- Cultural material: borrow colour logic and structure, credit the source in the
  art-direction file, and avoid sacred or ceremonial symbols.
- If the client already has strong equity (a colour or logo people know), keep it
  and build the new direction around it.
