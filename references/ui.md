# UI and web design tells (non-Wikipedia)

_Loaded on demand from `anti-ai-tells`._

### 3. UI and web design

**NON-Wikipedia section.** Wikipedia (searched 2026-12-13: `"purple gradient" AI website` returned 0 hits; `AI slop` and Commons media pages cover images/video, not web UI) has no visual web-design tells list. Every item below is from the NON-Wikipedia sources cited in the bibliography. The common cause (Codex Design, SCALR): a brief with gaps gets filled with the most frequent pattern in training data, so unrelated businesses get the same page.

| Tell | Fix |
|---|---|
| Purple-to-blue (violet-to-indigo) gradient: hero background, buttons, glow behind hero; gradient clipped into headline text | One brand colour, flat. Gradients only where they encode meaning. Solid ink for headlines. |
| One default font everywhere: Inter/Geist/system sans at near-identical weights, or one fashionable Google font for everything, no hierarchy | A type scale with real size/weight contrast; a display face chosen for this product, not the framework default. |
| Everything centred: hero, section titles, cards, footer | Left-align body and titles. Centre only short single items. |
| Three identical feature cards: icon in a coloured circle, two-word title, one vague sentence, x3 in a perfect grid | Fewer features, each specific, each with its own proof (screenshot, number, name). |
| Same radius and same soft shadow on every card, button, image | Vary radius by hierarchy. Only raised elements cast shadows. |
| Glassmorphism/frosted cards, neon glow, cursor-following glow, on dark backgrounds | Hierarchy from spacing, type, and contrast, not effects. Frosted glass also breaks guaranteed contrast. |
| Emoji or untouched generic icon set (e.g. default Lucide) as illustration: sparkles, rockets, locks in circles | Show the product: real screenshots, photos, UI. Use a deliberate, consistent icon system where icons are needed. |
| Low-contrast dark mode: mid-grey text on near-identical background | Meet contrast minimums (WCAG AA: 4.5:1 body text). Test on a phone outdoors, not only a calibrated monitor. |
| Cards with a coloured left border stripe; badge/eyebrow uppercase label above every heading (`01 / 02 / 03` numbering, hairlines) | Real hierarchy: heading, space, image. Eyebrow/numbering only where sequence is real. |
| Uniform rhythm: every section same height, padding, structure; every section fades in on scroll | Vary section size and layout to give pace. Animate sparingly, respect reduced-motion. |
| Stock imagery: abstract 3D blobs, generic illustrations, no product image, no social-share image | The product itself. Real photos/screenshots. Include an OG image. |
| Filler copy and invented proof: `Unlock the power of`, `seamless`, `Fast. Secure. Simple.`, `Trusted by 10,000+ teams`, `Sarah K., CEO` | Say what it does, for whom, with verified numbers. Real names/logos/quotes, or none. Never invent a testimonial or a metric. |
| Second-wave defaults (Codex Design, late 2026): cream + serif + terracotta palette, one italic serif accent word in the headline, grain texture | Do not swap one uniform for the next. Derive palette, type, and texture from the brand, product, and audience, and note the choice. |

One tell is taste. A page showing six of these together, with no brand-specific decision visible, reads as generated.

### Evidence notes (2026-12-20)

- The visual checklist above comes from industry guides and observational data (Codex Design, SCALR, Fountain Institute, Anti Web Slop 509-site data, NN/g tool reviews). Those sources show prevalence and practice, never proof about one page.
- Peer-reviewed or empirical support for the broader risk: arXiv 2603.13036 on design homogenization in web vibe coding; arXiv 2611.29822, where none of 90 generated baseline sites was fully accessible and color contrast was the most frequent violation (average 80.43 violated elements); CHI 2025 (`10.1145/3706598.3713564`) on stylistic homogenization.
- Treat a visual tell as a cluster signal with context: a single gradient, radius, or typeface proves nothing.
