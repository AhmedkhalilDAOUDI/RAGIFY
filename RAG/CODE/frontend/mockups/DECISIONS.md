# Front-end decisions (14 Dec 2026)

Chosen one question at a time; the mockups in this folder show each option.

| Topic | Decision | Mockup |
|---|---|---|
| Audience | Thesis jury and real users equally | |
| First screen of the workspace | The question bar | |
| Theme | Dark | |
| Sources | Inline popover on each citation | a.html |
| Motion | Rich | |
| Character | A: one living orb (large orb under the pending question, small done orb on finished answers) | a.html |
| Documents | Drag files anywhere on the page; list in a slide-over panel | |
| Empty workspace | Big idle orb, one line, three example questions | empty.html (1) |
| Landing | Full landing page: hero orb, 10 steps, 6 modes, MultiHop-RAG results, closing call to action | landing3.html |
| Knowledge graph | Orb clusters: one orb per document, entities orbiting, bridges for shared entities | graph.html (2) |
| Research mode | Pipeline replay: rail of step orbs under the answer, each opens its passages and score bars | research.html (1) |
| Sign-in | None for the demo (open shared workspace); accounts stay for private installs | |
| Palette | Silver: neutral black, silver-white orbs, ice-blue citations | palettes.html (3) |
| Mobile | Desktop first; phones get a readable basic layout | |
| Type | Rounded sans interface (ui-rounded / SF Pro Rounded), book serif answers (Iowan Old Style / Charter); system fonts only | fonts.html (3) |
| Upload feedback | The file flies into the big orb, which narrates reading, embedding, linking, ready; a toast confirms | upload.html (1) |
| Languages | Keep EN + FR with the header switch | |
| Errors | The orb dims, one plain sentence says what happened and what to do, one action button | errors.html (A) |
| Landing to workspace | The hero orb shrinks and glides into the workspace idle orb; landing fades out, workspace fades in | transition.html (1) |
| Sound | Subtle tones on by default (answer ready, file absorbed), speaker toggle in the header | |
| Header | Full bar: logo orb, Ask / Knowledge graph switch, Documents count, sound toggle, EN/FR | header.html (1) |
| Answer streaming | Word by word beside a small orb; a citation retry may clear and restart the text | streaming.html (1) |
| Example questions | Built from document titles plus the most-connected entities in the knowledge graph, no model call; three fixed questions when no documents are loaded | |
| Documents panel | Slide-over list from the right: type badge, pages, passages, indexed date, delete; drop hint at the top | documents.html (1) |
| Orb states | Keep all 12, rework idle, listening, verifying, done and failed so each reads by motion alone in silver; failed gets a soft red tint | orbs.html |
| Bars | Subtle border beam on the header bar and the question bar: a faint light slowly circling the edge, brighter while RAGIFY is working | |
| Keyboard | Only Enter (ask) and Esc (close panels and popovers) | |
| Delete | Confirm dialog naming the file and its passage count, saying it cannot be undone; Cancel / Delete | |
| Landing ending | Done orb + "Try it on your own files" + Start asking, then a four-column credits footer (project, author/supervisor/school, built with, links); supervisor and school names still needed | ending.html (3) |
| Citation popover | Opens on hover, closes when the pointer leaves; keyboard focus shows it too (accessibility floor) | |
| Landing steps | Pinned scroll story: the section pins, one big orb morphs through the 10 steps with their text, then releases | |
| Question bar controls | Settings button inside the bar opens a popover: search mode (all 7), sources stepper, Research mode toggle | controls.html (2) |
| History | Thin left rail of past questions; clicking one shows that answer in the centre | |
| History storage | Saved in the browser (local storage) across visits; nothing stored on the server; a "Clear history" action in the rail | |
