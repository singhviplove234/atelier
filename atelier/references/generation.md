# Pictures, video, sound and 3D made by a model during design

Added in 2.37.0 (30 Dec 2026). The rule of that day: for any kind of generation during design, this plugin uses Higgsfield when its tool is connected. This file says when a model makes an asset, how the cost is agreed, how each asset is checked and recorded, and what a generated asset may never stand in for. Nothing was generated for this release and no credit was spent.

## Where this comes from
- The connected Higgsfield tool's own instructions, as a session showed them on 30 Dec 2026.
- Another plugin by the same author, whose keeper read Higgsfield's own model list and site inventory on 27 Dec 2026 and keeps its own test findings. That record counted 76 video, 64 image, 17 3D and 13 audio models on that day.
- What each model is said to be good at comes from sellers' and resellers' pages read for that plugin on 15 and 28 Dec 2026. They are claims. This plugin has tested none of them.

Higgsfield is a separate paid service, and this plugin has no connection with its maker. Names, models and prices on the service change monthly. The connected tool's live list is the truth for what can be run today; this file names no model as a fixed choice.

## What it is for in design
| Need | What is made | Then |
|---|---|---|
| The look of a brand or a page, before any screen | up to three mood stills | the owner picks one; `/pf-design` builds from it |
| A hero or section picture | a still at the size the page needs | compressed to the page's weight budget (`performance-budget.md`) |
| Texture, pattern, background | a still, or a tile | checked for a visible seam |
| Icons, a mark, an illustration set | vector output where the tool offers it | redrawn or cleaned by hand before it ships; a logo follows `brand.md` |
| A short loop for a hero or an in-view video | a clip of a few seconds | follows the video rules in `design-standard.md` and `motion.md` |
| A 3D object for the `scene_3d` option | a model file | follows `scene-3d.md`, including its weight limits |
| Voice, music or sound for a launch video | an audio file | `/pf-promo` records it in the brief pack |
| A cut-out, a wider crop, a larger size of a picture that already exists | an edit of that picture | the original is kept beside it |

## The rules
1. Look, do not remember. Before the first request in a session, read the tool's live model list and its own instructions. Use the tool's default model unless the list shows one whose stated purpose fits the job better; say which and why in one line.
2. Cost first. Ask the tool for the cost of the exact job and for the balance. Tell the owner the number of credits, what will be made and how many. Generate only on his yes for that job. One yes covers that job and nothing after it.
3. Never repeat on your own. A result that looks wrong is shown with what is wrong; a second try is a new job with a new cost and a new yes.
4. Drafts are small. Explore at the lowest size that shows the idea; make the final size only for the one that was picked.
5. Give it the brand. The request carries the colours as hex values, the type, the voice card (`writing-voice.md`) and any approved picture as a reference. A reference file goes in through the tool's own upload step. Nothing private goes in: no customer's data, no key, no screenshot of real records.
6. Check before showing. Open every result at full size. Look for wrong hands and limbs, lettering that is not words, objects that make no sense, a seam in a tile, colours that are not the brand's, and the look that marks a picture as made by a model (`design-standard.md`, the AI-look check). A pass given at a glance was wrong once in the other plugin's own record.
7. Keep it in the project. Each kept asset is downloaded into `<project folder>\design\generated\` and listed in `GENERATED.md` there: file, what it is for, tool and model, the request in full, references used, day, credits, the tool's job number, and the owner's words of approval. An asset that exists only on the service is not kept.
8. It ships like any other asset. A web format, the right size, alt text written by `writing.md`, inside the weight budget. The builder receives files and the list; it does not generate.
9. A Code session generates only when the note that gave it the work quotes the owner's yes and a credit ceiling. Otherwise generation is asked for by the conversation that designs.
10. No tool, no pretending. When no generation tool is connected, say so in one line and go on with the owner's own photographs, licensed stock, or graphics drawn in code.

## What a generated asset never stands in for
- The real product, a real result, a real place or a real customer. A product page shows the owner's photographs of the product. A generated picture of a product that exists is a mood picture, labelled so in the design, and replaced before go-live.
- A real person. No picture is made of a named or recognisable person, and no likeness of the owner or his team without his own yes for that picture.
- Someone else's work. No brand mark, known character, or the recognisable style of a named living artist.
- Evidence. Reviews, certificates, press mentions, charts with numbers and screenshots of results are never generated.
- A fact. Where a law or a platform asks for a label on synthetic media, the label is added (`compliance.md`).

## What is not used
The service also offers a website builder, publishing to social platforms, advertising tools and rented computers. The factory builds, deploys and publishes through its own pipeline and gates; those parts of the service are left alone.

## State
`factory.json` holds `generation`: `tool` (what is connected), `allowed` (`ask`, the default, or `no` when the owner has said no generation for this project), `ceiling` (credits he has agreed for the project, or empty) and `spent` (credits used, added up from `GENERATED.md`). A request that would pass the ceiling is asked for again.

## Not checked here
- The service's terms for commercial use on the owner's plan. Read them on the service's own page before a public launch that uses a generated asset.
- The service's command line. The other plugin runs long batches through it in a Code session; this plugin has not run it.
- Any claim about which model is best at what.
