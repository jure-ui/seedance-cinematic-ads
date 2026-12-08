# 13 · Motion design and finishing in Krea Motion

The last stage of the path (G1, stage 9). The clips are generated and picked; this section covers everything laid over them: hook text, captions, end cards, interface overlays, charts, and the sounds those make. House tool: **Krea Motion**, Krea's browser editor that builds scenes as code (text, shapes, numbers and timing are real objects, not generated pixels), so exact text and numbers are safe here (E5). It takes footage as video layers, images, text and effects, and it can be driven from the chat through the Krea connector. Most rules below come from our own motion-design pack (a 35-second dialogue film built in Krea Motion, Dec 2026); where a number is our own untested choice it says so.

## Order of work

**M1 · Lock the cut, then lay out, then design, then move, then sound, then check.** (1) Lock the cut: overlays are timed to words and gestures in the picture. (2) One layout frame per shot with a thirds grid; place every element before building anything. (3) Design each element as a still at its final look. (4) Motion. (5) Sound, from a cue list. (6) Checks on the exported file. Skipping to step 4 is how a film gets rebuilt three times. Source: our own motion-design pack (a 35-second dialogue film built in Krea Motion, Dec 2026)

## Motion

**M2 · Ease everything, and use one arrival and one spring for the whole ad.** Nothing moves at constant speed except a loop or typing. Entrances decelerate (`cubic-bezier(0.16,1,0.3,1)`), exits accelerate (`cubic-bezier(0.7,0,0.84,0)`). Pick one arrival and reuse it: fade in over 0.2 s, scale 0.92 to 1 with a small rise on one spring that settles in 0.5 s, a quick blur to sharp. Small pops (bubbles, pills) get a snappier version of the same spring. The exact numbers are our choice; the rule is one family. Source: our own motion-design pack (a 35-second dialogue film built in Krea Motion, Dec 2026) · [motion-design-skills](https://github.com/iart-ai/motion-design-skills) (MIT)

**M3 · Three layers of motion, or it looks flat.** Primary: the panel or line arrives. Secondary: its number counts, its chart draws, a light sweep crosses it. Ambient: a little grain over footage and graphics alike, so they sit in the same picture. Source: [motion-design-skills](https://github.com/iart-ai/motion-design-skills) (MIT)

**M4 · Container first, content after; a number counts once and lands on its word.** The panel starts arriving, and about two frames later its content starts. A number counts up once (about 0.6 s, decelerating, in tabular figures) and lands on the spoken word that says it. After arriving, an element holds still: scale exactly 1, no drift. Source: our own motion-design pack (a 35-second dialogue film built in Krea Motion, Dec 2026)

**M5 · Be at rest before a cut, and spend one big transition per ad.** No spring still settling on the cut frame. Exits are short (0.15 to 0.2 s) or are the cut itself. One showy transition per film, usually into the offer or end card; a second one cheapens both. Source: our own motion-design pack (a 35-second dialogue film built in Krea Motion, Dec 2026)

**M6 · An element that belongs to a scene stays up for every shot of that scene.** Shown in the wide, gone in the insert, back in the close-up reads as a glitch. Choose one size and one position that is clear in all framings of the run (often the top band), and let the story advance inside the element across the cuts. Check with a strip at ten frames a second. Source: our own motion-design pack (a 35-second dialogue film built in Krea Motion, Dec 2026)

## Text and captions

**M7 · Give every line its reading time.** Budget: words ÷ 3.5 in seconds, never under 0.8 s, plus 0.3 s for a number or a name; entrance and exit come on top. One caption on screen at a time; the next one starts where the last one ends. Captions fade in with a small rise; headline cards may arrive word by word (about 0.14 s apart). On a 1920x1080 canvas captions are at least 46 px and nothing meant to be read is under 24 px. No quotation marks, no speaker names. When speech is faster than the budget, say so; do not hide it. Source: [kinetic-typography skill](https://github.com/SkillMedev/skills) (MIT) · our own motion-design pack (a 35-second dialogue film built in Krea Motion, Dec 2026)

**M8 · Use the real thing, and only approved values.** A product panel is rebuilt from the client's own design kit with the real logo file, carrying only fields with approved values: copying a real screen's layout can carry in numbers nobody approved. Apps on screen behave as they do in life, timed to the performance (the bubble pops as the thumb presses send). Third-party interfaces, names and sounds need clearing or replacing with generic ones before an ad is published. Every name and number on screen is approved copy or flagged as a placeholder; client rules apply here exactly as in the script (no amount on a bonus, the fixed financial-aid line). Source: our own motion-design pack (a 35-second dialogue film built in Krea Motion, Dec 2026)

## Sound

**M9 · Few sounds, each with a cause on screen, each on its frame.** No sound on a plain cut; one transition sound per film. A sound sits on the frame its element arrives or just after, never before. The same thing makes the same sound every time. Targets: effects about 6 dB under dialogue, music 18 to 20 dB under speech, -14 LUFS overall, -1.5 dB true peak. Set loudness with one gain and a limiter. Never cut inside a sound, and end the last voice line at least half a second before the picture ends (E7). Source: our own motion-design pack (a 35-second dialogue film built in Krea Motion, Dec 2026) · [video-sound](https://github.com/varghq/skills) (MIT)

## Building it in Krea Motion

**M10 · Static parts are images, only what changes is live, footage is a muted video layer.** Draw each fixed element (panel, card, bubble) as a still with the real fonts and logo and place it as an image layer; make live only what changes: numbers, typed text, timers, chart reveals, highlights. Each scene's footage is one video layer with its own volume at zero; the soundtrack is built separately and joined to the export. Effects that earn their place: a light sweep across a panel or logo, a linear wipe to draw a chart, grain over each scene, a drop shadow under dark panels. Small changes are edits to the same project so its link stays valid. Through the Krea connector the routine is: read the motion prompting guide, list presets and effects, create the project, lint it, edit, export. Go by the connector's live tool descriptions; names change. Source: our own motion-design pack (a 35-second dialogue film built in Krea Motion, Dec 2026) · [Krea Motion](https://www.krea.ai/motion)

**M11 · Check every export, frame by frame.** (1) Size, frame rate, frame count and length with `ffprobe`. (2) Every cut on its planned frame, with no blended frame either side. (3) Every frame for a brightness dip or dropped footage. (4) A ten-frames-a-second strip across each run of shots that shares an element. (5) Every number and name against the approved list. (6) Loudness and true peak on the final file, then a person listens. A one-frame-a-second sheet cannot show a one-frame fault. Known Krea Motion behaviours to design around:

| Behaviour | What to do |
|---|---|
| Left- or right-aligned text is positioned by its centre unless anchored | Anchor it at the edge it aligns to |
| Document motion blur blends frames across scene boundaries | Leave motion blur off in a film with hard cuts |
| A cut can land one frame late | Verify cut frames on the export; nudge scene lengths by under a millisecond |
| An export can drop the footage on a single frame | Check every frame; re-export |
| A 4K export is sometimes ten times slower | If under a tenth is done after two minutes, export only the changed scene and join it |
| A single-scene export and a full export can use different colour matrices | Convert before joining |
| 24 fps footage in a 30 fps document repeats frames | Fine for delivery; count cuts in export frames |

Source: our own motion-design pack (a 35-second dialogue film built in Krea Motion, Dec 2026)

## What Krea Motion is for, and what it is not

| Job | Tool |
|---|---|
| Hook text, captions, offer and end cards, legal lines, logos | Krea Motion |
| Interface overlays, message bubbles, counters, animated charts | Krea Motion |
| Product or logo reveal film from a still (cut-heavy, textless) | Seedance 2.5 on Krea, then type in Krea Motion |
| Characters, acting, talking shots, narrative animation | Seedance 2.5 or HappyWan (section 08), never Krea Motion |
| Hand-drawn texture, heavy compositing | An editor (After Effects, Premiere); Krea has plugins for both |

Open: export formats and limits are not documented publicly, and long-term pricing is not stated (free to try at launch, 28 Nov 2026). Read them off the tool. Sources: [Krea Motion launch coverage](https://www.vp-land.com/stories/krea-launches-krea-motion-an-ai-motion-graphics-editor-that-builds-scenes-from-code) · [Krea's skills repository](https://github.com/krea-ai/skills) (MIT)

## Social talking-head package

M12 to M14 are for **social 9:16 talking-head and UGC-style ads** (Reels, TikTok, Shorts). They are not universal: CTV, cinematic, game and product ads follow their own brief, platform spec and layout. When the job is not social talking-head content, say so and ask what the text layer should be.

**M12 · Social: a static headline on top, the biggest text in the video.** It stays up from the first second to the last, in a solid dark panel, on one or two lines across most of the width, at about 100 to 120 px cap height on a 1080 x 1920 frame; a second line (the question or qualifier) about half that size under it. The panel arrives first, then the words. It comes from the script's static text (S13), word for word. Source: our own test, an online-education talking-head ad (Seedance 2.5 on Krea, ElevenLabs, Krea Motion; 8 Dec 2026)

**M13 · Social: subtitles are the spoken words, timed from a transcript.** Chunks of 2 to 5 words, one chunk on screen at a time, bold white, below the chin and never over the mouth; hold a chunk until the next one starts when the gap is under 0.6 s. Timings come from a transcript of the finished clip (ElevenLabs speech-to-text through the connector, or a transcript the producer supplies), never from the script or a guess, and the transcript is checked against the locked lines. Only single key words get a highlight colour (AI, CYBERSECURITY), never a whole line. Short chunks will trigger reading-time warnings in the lint; keep them in sync with the mouth rather than stretching them. Source: our own test, an online-education talking-head ad (Seedance 2.5 on Krea, ElevenLabs, Krea Motion; 8 Dec 2026)

**M14 · Social: no text in the top 285 px or the bottom 285 px** of a 1080 x 1920 frame (scale it for other sizes), and keep text off the side edges. This is our house rule for social content. Platform guides reserve more at the bottom (Meta Reels about 35%, TikTok In-Feed 660 px), so if a placement preview shows the CTA bar over the subtitles, move them up. Source: our own test, an online-education talking-head ad (Seedance 2.5 on Krea, ElevenLabs, Krea Motion; 8 Dec 2026)

## Sound and export

**M15 · Music and sound effects come from ElevenLabs, quoted first, mixed under the voice.** Through the ElevenLabs connector, not Krea, so they cost ElevenLabs credits and no Krea units; quote first, and expect the charge to come in under the quote (music 345 against 632.5, three effects 8 against 27.5). Music: an instrumental at the exact length of the video, briefed by its job (P10), about 18 dB under speech, a little louder in the pauses, a short fade at the end. Sound effects: three at most, each on something you can see (M9), about 6 dB under the voice. Free polish to offer in Krea Motion at the same time: light film grain over the whole frame, one stronger transition at the turn to the offer, the headline panel before its text. Source: our own test, an online-education talking-head ad (Seedance 2.5 on Krea, ElevenLabs, Krea Motion; 8 Dec 2026)

**M16 · Export a preview after every round of edits, and always at the delivery spec.** Krea Motion exports cost nothing and play in the chat, so after each round of changes export and show it; the producer reviews it, not the AI. Every export is **1080p at 30 fps**, and **1080p at 29.97 fps for CTV**. The frame rate is a project setting, not an export option: set it on the project before exporting, then check the times of subtitles and effects. A 1080p export of a 480p draft is only scaled up; a clip that will run gets its 1080p finish first (G25). Source: our own test, an online-education talking-head ad (Seedance 2.5 on Krea, ElevenLabs, Krea Motion; 8 Dec 2026)
