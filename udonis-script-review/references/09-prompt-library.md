# 09 · Prompt library: templates, costs, review, fixes

Copy a template, replace the parts in [BRACKETS], delete blocks you do not need. The rules behind these templates are in section 08; the order of work is the path in G1. Lines in quotes are script lines: paste them from the approved script word for word.

## From script to prompts (stages 2 and 4 of the path)

1. Take the beat sheet (P1). Mark each beat: generated talking shot, generated B-roll, real footage, or editor graphic. Text, numbers, phone numbers and logos are always editor graphics (E5).
2. Group beats into clips. One location and one continuous moment per clip. Seedance 2.5 holds up to 30 seconds, HappyWan up to 45, but complex shots drift after about 18 seconds, so 8 to 15 seconds per clip is the safe size. No shot inside a clip under about 2 seconds.
3. Check the speech budget: plan about 2.5 spoken words per second, one line per beat, and a second of air before the first word (see the open questions below). A 12 second clip carries about 30 words. If the lines do not fit, split the clip. Do not let the model rush them.
4. Work out the cost from the cost card and put the plan and the budget in front of the writer (G2). Stop here until they say yes.
5. List the assets each clip needs (G5 to G9) and make the missing ones first.
6. Write one prompt per clip from the matching template. Hook clip first: it gets the most takes.
7. Draft at 480p one take at a time, review each, fix one thing at a time, then make the keeper (G3, G25 to G27).

## Cost card

Rates per second of video, as seen on the dates given. Prices change: use the tool's own quote when it can give one (Krea's preflight), and the writer's own rates when they give them. Estimate = seconds × rate × takes.

| Tool | Model and quality | Rate | Seen |
|---|---|---|---|
| **Krea** (compute units), house default | Seedance 2.5 draft, 480p | about 76 per second | quotes of 3 to 7 Dec 2026 |
| | Seedance 2.5, 720p | about 171 per second | |
| | Seedance 2.5, 1080p (new take or finish) | about 421 per second | |
| | Seedance 2.5, 4K finish | about 677 per second | |
| | Location plate / character sheet made on Krea | about 15 / about 38 each | |
| | Seedance 2.5 draft with 2 references, 480p, 23 s, audio on | 1,749.53 (about 76 per second), charged | 8 Dec 2026 |
| | Seedance 2.5 Flash, 480p, 23 s, 2 references | 1,144.53 (about 50 per second), quote | 8 Dec 2026 |
| | HappyWan, 480p, 23 s, 2 references | 851.85 (about 37 per second), charged though the job hung | 8 Dec 2026 |
| | Krea Motion edits and MP4 exports (480p and 1080p) | 0, measured from the balance | 8 Dec 2026 |
| **ElevenLabs** (credits, connector) | Music v2, 23 s instrumental | quoted 632.5, charged 344.92 | 8 Dec 2026 |
| | Sound effects v2, three of 0.5 to 1 s | quoted 27.5, charged 8.33 | 8 Dec 2026 |
| ChatGPT image generation | Sheets, plates, stills | no Krea units; inside the ChatGPT plan | |
| Higgsfield (credits) | Seedance 2.5 draft, 480p | 3 per second | late 2026 |
| | Finish a picked draft at 1080p | 12 per second | late 2026 |
| | Seedance 2.5 new take, 1080p | 16 per second | 7 Dec 2026 |
| | HappyWan, 1080p | 6.25 per second | 7 Dec 2026 |
| | Image (sheet, plate, still) | 1 to 5 each | |

Worked example: three UGC clips of 12 seconds on Krea, three drafts each, keepers finished at 1080p. Drafts 3 clips × 3 takes × 12 s × 76 = about 8,200. Keepers 3 × 12 s × 421 = about 15,200. Stills from ChatGPT: no units. Planned total about 23,400 units; with one draft per clip, about 17,900. Say both numbers.

Sources: Krea rates from the quotes recorded in [seedance-cinematic-ads](https://github.com/flyingdutchman101/seedance-cinematic-ads); Higgsfield rates read from [@dankieft](https://www.youtube.com/watch?v=ipL474G8HrY)'s videos.

## Generating on Krea from the chat

Krea runs an official connector, so Claude and ChatGPT can send jobs straight into a Krea workspace instead of the producer pasting prompts by hand.

- **Connect.** Claude: add Krea as a connector (server `https://api.krea.ai/mcp`), sign in with the Krea account and pick the workspace. ChatGPT: install the Krea plugin from ChatGPT's plugin directory, sign in, pick the workspace. Jobs are billed to the workspace picked at sign-in; to change it, disconnect and reconnect.
- **What it can do.** List models, read a model's input schema, upload assets, generate images and video, check a job, cancel a job.
- **The quote.** A generate call with preflight on creates no job and returns the cost in compute units, whether that number is an estimate, the balance and whether the job is affordable. That is the number for the gate line (G2).
- **The routine.** Schema once, upload after the upload gate, preflight, gate line with the quote and the balance, the writer's yes, one generate call, poll the job, review (G3, G26). A cancelled job is not billed.
- **Uploads in ChatGPT.** The chat cannot pass its own generated stills, or files attached to a message, to Krea. Krea opens an upload control in the chat and the producer drops the saved files into it. Save each approved still as soon as it is approved.
- **Faces.** Krea's guide warns that Seedance may block realistic faces in reference images. In our 8 Dec 2026 run it accepted the character sheet and gave the keeper; HappyWan hung on the same job. Try Seedance first, HappyWan if Seedance refuses (G4, G34).
- **Moving files between tools.** Nothing passes between ChatGPT's images, ElevenLabs audio and Krea on its own. The producer saves the file and drops it into the upload box Krea opens in the chat. If the box will not take it, ask the chat for a signed Krea upload link (POST, raw bytes, the file's own content type, valid 15 minutes) and upload to it; the reply gives a file id to pass back (G35).
- **Exports.** Krea Motion exports cost nothing (measured 8 Dec 2026) and play in the chat, so the producer reviews a preview after every round of edits (M16).
- **Keep the client asking.** The first time Claude uses Krea it offers "allow once" or "always allow". Leave it on asking each time for generate: it is the only lock that does not depend on the AI following the skill.

Source: [Krea's MCP docs](https://www.krea.ai/docs/developers/mcp) · [Krea MCP](https://www.krea.ai/mcp)

## Gate lines

Ask with one line that starts with the word GATE, so nobody misses it and the checker can find it. One gate per message is enough; the reply stops there.

```
GATE · plan and budget: 3 clips, 36 s, Seedance 2.5 on Krea. Estimate 17,900 to 23,400 units (rates of Dec 2026; an estimate, not a quote). Go ahead with the assets? Reply yes, or tell me what to change.
GATE · upload: Maria's sheet, the porch plate and her voice clip would go to your Krea workspace. OK to upload? Reply yes or no.
GATE · take: clip 1, draft 1, Seedance 2.5, 12 s, 480p. Krea quote 912 units, balance 41,300, spent so far 0. Generate this one take? Reply yes or no.
GATE · keeper: clip 1, finish draft 2 at 1080p, 12 s. Krea quote 5,052 units, spent so far 1,824. Finish it? Reply yes or no.
```

## Review sheet and take log

One sheet per take, filled in from the clip (G26). "Fine" is an answer; a blank is not.

```
REVIEW · clip 1 · take 2
Identity (face, hair, the two details, outfit):
Location against the plate:
Action (every written action, once, in order):
Camera:
Light:
Acting:
Artifacts (hands, teeth, eyes, text, extra people):
Space for text:
Speech (word for word, right voice; who listened):
Other sound (music, echo):
VERDICT: use whole / use 2.0 to 9.5 s / retake, change one line: ... / drop
FINDING: one line on what this take showed
```

The take log is one row per take (G30):

| Clip | Take | Model, quality | Seconds | Cost | Approved by, when | Verdict | Finding |
|---|---|---|---|---|---|---|---|
| 1 hook | draft 1 | Seedance 2.5, 480p | 12 | 912 units | Ana, 8 Dec, "yes go" | retake | Second line rushed: two lines do not fit 5 s |
| 1 hook | draft 2 | Seedance 2.5, 480p | 12 | 912 units | Ana, 8 Dec, "ok" | use 0.5 to 11 s | Splitting the beat fixed the pace |

## Template A · UGC-style talking shot (Seedance 2.5)

Settings: 9:16, 12 to 15 s, 480p draft, audio on. Attach: character sheet, location plate, voice clip. On Krea a 12 second draft is about 912 units.

```
GOAL
[Maria, a homeowner in her 50s] films herself on her phone [on her front porch] and tells a friend what happened. It must look like real phone footage, not an ad.

REFERENCES
@Image 1 is [Maria]'s identity: face, build, hair, outfit. Do not recast, do not beautify, do not use the image background.
@Image 2 is the location: [front porch of a single-storey house, late afternoon]. Keep its light direction.
@Audio 1 is [Maria]'s voice only. Do not use its words or its background sound.

SCENE
[Maria] stands [on the porch] holding her phone at arm's length in selfie position. [Late afternoon, soft light from camera left, the street out of focus behind her.]

TIMELINE
[0-4 s] Medium close-up, chest up. She looks off to the side, then turns to the lens and speaks.
Maria (@Audio 1): "[HOOK LINE]"
[4-9 s] She shifts her weight and glances back at [the house].
Maria (@Audio 1): "[LINE 2]"
[9-14 s] She steps closer so the framing tightens a little, and nods once.
Maria (@Audio 1): "[LINE 3]"
End state: she holds eye contact with the lens, mouth closed.

CAMERA AND PERFORMANCE
Handheld phone held by [Maria]. Continuous small hand tremor and slight tilt corrections. No dolly, no zoom, no cuts. She talks like she is telling a friend: uneven pace, small pauses, one short breath before the last line. No presenter energy.

SOUND
Close phone-mic voice, light wind, one distant car. No music. No subtitles.

STYLE
Realistic smartphone footage, natural exposure, no cinematic grade, visible skin texture, slightly soft focus.

KEEP CONSISTENT
Same outfit, hair and location for the whole clip.

EXCLUSIONS
No on-screen text, logos, REC icon, timestamp or beauty filter. No extra people. The phone is never visible.
```

## Template B · The same shot for HappyWan

Settings: 9:16, 12 to 15 s, 480p or 720p test, audio on. Same attachments. Voice must be an audio file, not a video.

```
Generate single shot. [14] seconds, vertical, realistic smartphone selfie footage, one continuous take with no cuts.

[Maria]'s appearance references Image 1 (face, build, hair, outfit only, not its background). The location references Image 2. [Maria]'s voice timbre references Audio 1.

[Maria, a homeowner in her 50s,] stands [on her front porch] holding her phone at arm's length. [Late afternoon, soft light from the left.] The camera is the phone in her hand: small hand tremor, slight tilt corrections, no zoom, no dolly.

Shot 1 [0-4s] Medium close-up. She looks to the side, turns to the lens. Maria says: "[HOOK LINE]"
Shot 1 continues [4-9s] She shifts her weight and glances back at [the house]. Maria says: "[LINE 2]"
Shot 1 continues [9-14s] She steps closer and nods once. Maria says: "[LINE 3]" She ends looking into the lens.

Lip sync. Natural, uneven pace like talking to a friend. Close phone-mic voice, light wind. No background music. No subtitles.

Negative prompt: on-screen text, watermark, extra people, camera cut, zoom, beauty filter, studio lighting
```

## Template C · Hook shot: one take, one timed surprise

Settings: 9:16, 6 to 8 s, 480p draft, audio on. Run it in both models and keep the better take (G4, G22).

```
GOAL
One single continuous [8]-second live-action shot filmed on a phone. An ordinary moment, then [THE SURPRISE] at second [4]. The viewer should ask why that happened.

REFERENCES
@Image 1 is [the man]'s identity. Do not recast. Do not use its background.
@Image 2 is the location: [a small kitchen, three-quarter view, morning].

TIMELINE
[0-4 s] [He stands at the counter filming a brown stain on the ceiling, phone raised, muttering.] Handheld, slight tremor.
[4-5 s] [A ceiling panel gives way and water drops onto the counter.] The operator jerks back, the frame tilts, then corrects.
[5-8 s] Crash zoom toward [the hole in the ceiling]: fast lens snap, brief focus loss, settles sharp. [He lowers the phone slightly, stunned.]
End state: [the hole fills the frame, water still dripping].

SOUND
Raw phone-mic audio: [a creak, a wet crack, water hitting the counter, one sharp inhale]. No music. No dialogue. No subtitles.

STYLE
Cheap smartphone footage, flat available light, slight motion blur, the camera is late on the action.

EXCLUSIONS
No slow motion. No cuts. No text or overlays. No extra people.
```

## Template D · Found-footage montage ("caught on camera")

Settings: 9:16, 6 to 9 s. Each clip is one action from start to impact, then a hard cut. No build-up, no aftermath.

```
[GENRE, e.g. home disasters caught on phone]. [5] hard-cut clips of about 1.5 seconds each, filmed by bystanders, [8] seconds total.

CAMERA LOOK
Cheap smartphone and old camcorder footage. Handheld and unstable, whip pans that overshoot, clumsy digital zooms, autofocus hunting, motion blur, exposure pumping, washed-out colour, low-bitrate softness. Accidental framing, subject half out of frame.

RHYTHM
Each clip is one action from start to impact, then HARD CUT.

CAST
[Each person: who they are and a fixed outfit.] Ordinary unbranded locations.

SHOTS
[SHOT 1 / 0-1.5 s] [one action]. HARD CUT.
[SHOT 2 / 1.5-3 s] [one action]. HARD CUT.
[SHOT 3 / 3-4.5 s] [one action]. HARD CUT.

SOUND
Raw phone-mic audio per clip, cut off at each hard cut. [Named sounds.] Wordless bystander reactions. No dialogue, no music, no subtitles.

EXCLUSIONS
No UI, timestamp, REC icon, text, watermark or logos. No cartoon or CGI look.
```

## Template E · Cinematic scene, several shots in one generation

Settings: 16:9 or 9:16, 15 to 24 s, 480p draft, audio on. Write the shot plan first (G21). Past 18 seconds, split into two generations and chain them.

```
[GOAL]
[A grown son walks through his late father's empty house and decides to let it go.] Quiet, restrained, cinematic. [20] seconds.

[REFERENCES]
@Image 1 is [Daniel]'s identity: face, build, outfit. Do not recast, do not beautify.
@Image 2 is the hallway, @Image 3 is the living room. Use them as the only locations. Light comes only from the windows shown.
@Audio 1 is [Daniel]'s voice only.

[STAGE 1 / 0-5 s / the door]
Camera: wide, locked off, from inside the dark hallway looking at the front door.
Action: the door opens, daylight cuts in, [Daniel] stands in the doorway and does not step in yet.
Sound: key in the lock, door hinge, street noise that fades as the door closes.

[STAGE 2 / 5-11 s / the room]
Camera: follow shot from behind his shoulder, slow, at walking pace.
Action: he walks into the living room, stops, runs two fingers along a dusty shelf.
Sound: floorboards, his breathing.

[STAGE 3 / 11-17 s / the decision]
Camera: slow dolly in from medium to close-up on his face, shallow depth of field.
Action: he looks at [a framed photo], jaw tightens, he breathes out and sets it face down.
Daniel (@Audio 1): "[LINE]"

[STAGE 4 / 17-20 s / leaving]
Camera: locked-off wide of the empty room.
Action: he walks out of frame. The room stays empty.
End state: empty room, door light on the floor.

[VISUAL STYLE]
[Paste the project style block. Example: 35mm lens, f/1.8, shallow depth of field, fine film grain, muted desaturated grade, soft window light, deep shadows.]

[AUDIO]
Room tone and the sounds above only. No music. No subtitles.

[MAINTAIN CONSISTENCY]
Same jacket, same unshaven face, same grey daylight in every stage.

[EXCLUSIONS]
No other people. No slow motion. Nobody looks into the lens.
```

## Template F · Animated or talking-animal scene

Settings: 16:9 or 9:16, 10 to 17 s, 480p draft, audio on. HappyWan first (G4, G23). Attach: start frame, character sheets, voice clips.

```
REFERENCES
@Image 1 is the start frame: [a ginger cat sitting on the edge of a roof gutter, a man on a ladder below]. Match its composition and style exactly.
@Image 2 is the cat's character sheet. @Image 3 is the man's character sheet.
@Audio 1 is the cat's voice. @Audio 2 is the man's voice.

CAMERA
Locked to the start frame for beats 1 and 2. Hard cut to a close-up of the cat for beat 3.

ACTION
1. The cat looks down at the gutter, then at the man. Its tail flicks once.
2. The man stops climbing and looks up.
3. Close-up: the cat leans toward the lens and narrows its eyes.

PERFORMANCE
The cat's mouth moves only on its own lines. The man does not move while the cat speaks. Small ear and whisker movement between lines.

DIALOGUE
1. Cat (@Audio 1): "[LINE 1]"
2. Man (@Audio 2): "[LINE 2]"
3. Cat (@Audio 1): "[LINE 3]"

STYLE
[Paste the project STYLE block unchanged.]

FINISH
[Paste the project FINISH block unchanged.]

KEEP CONSISTENT
Cat: white patch on the left ear, no collar. Man: red cap, tool belt on his right hip.

EXCLUSIONS
No music. No subtitles. No extra animals or people. No text.
```

## Template G · B-roll insert

Settings: 5 to 7 s, no dialogue. A cheaper model is fine for simple inserts. Keep the upper third clean if text goes there.

```
[Close-up of a hand placing a set of house keys on a kitchen counter next to a stack of paperwork.] One slow action, then stillness. Locked-off camera, [soft morning window light from the left], shallow depth of field. Sound: keys on stone, quiet room tone. No music. No dialogue. No text. The upper third of the frame stays empty.
```

## Template H · End card clean plate

Settings: 4 s, generate several takes. All text goes on in the edit.

```
Fixed [high-angle] camera, no movement, no zoom, no cuts. [The couple stand on the lawn in front of the house] in the left half of the frame, looking at each other, small natural movement. The right half of the frame is a protected empty area for graphics: plain [sky and hedge], nothing enters it. No text, no logos, no people in the right half. Sound: light wind, birds. No music.
```

## Edit, extend, upscale, sound

Edit one thing in a finished take (G28):

```
@Video 1 is the master. Keep its framing, camera movement, lighting, timing and audio exactly as they are. Only change [the yard sign from red to blue]. Nothing else changes.
```

Continue a scene (attach the last 3 seconds of the previous clip, plus the same references):

```
@Video 1 is the end of the previous shot. Continue directly from its last frame with the same character, outfit, location and light. [NEW ACTION, with timeline.] 
```

Same take from a second angle:

```
@Video 1 is the A-camera take. @Image 1 shows the same room from the side. Generate the same performance, same timing and same audio, seen from the side angle in @Image 1.
```

Sound-effects pass for a silent clip (generate at the lowest quality, then use only the audio):

```
@Video 1 is the reference. Match its length and every action exactly. Generate a synchronised sound-effects track: [list each visible event and its sound, in order]. No music. No dialogue.
```

## Asset prompts

Character sheet (image model, 16:9):

```
One horizontal image, three equal vertical panels with thin clean separators, the same person in all three. Left: full body, front, head cropped at the chin. Centre: full body, back. Right: tight chest-up portrait in three-quarter view. CHARACTER: [age, build, height, hair, face details, vibe]. OUTFIT: [head to toe: garments, colours, fabrics, fit]. Flat mid-grey background, no floor line, soft shadowless light, realistic matte skin with pores and fine lines, 50mm lens, soft film grain. No text, no labels.
```

Location plate:

```
Three-quarter wide-angle view of [an empty 1980s kitchen with oak cabinets], [morning, soft daylight from the window on the left]. Two walls visible. No people, no pets, no text. Clear air, no haze, no sunbeams, no blown-out windows. [Style block.]
```

Product or document sheet:

```
Product sheet of [ITEM] on a flat mid-grey background: front, back, side, three-quarter view, one in-hand shot for scale, close-ups of the logo and of the label. Soft even light. Keep every word on the label exactly as in the reference image.
```

Realistic still (CTLT order: camera, tone, subject, lighting, texture):

```
[Candid phone snapshot, wide lens, slightly tilted, waist-up framing, slight motion blur.] [Rushed, a little chaotic, like a neighbour grabbed the shot.] [A woman in her 50s carrying a moving box out of a front door.] [Harsh midday sun from the right, hard shadows.] [Creased cardboard, flyaway hair, scuffed door frame.]
```

Style block request (to the AI, with the lookbook attached): "Describe the lighting, colour, lens and texture of these stills as one reusable style block, 60 words, no brand, film or artist names."

## Camera table

Open the beat with a framing line: shot size (wide, medium, close-up), side (front, three-quarter, profile, back, over the shoulder), height (eye level, low, high) and lens (24mm wide, 50mm, 85mm). Then write the move as: Movement (what the camera does and around or toward what), Speed, Framing (what stays constant), End (the last frame).

| Move | What it is | Use it when |
|---|---|---|
| Static, locked off | Tripod, no movement | Attention stays on the subject or the line. Also for end cards |
| Handheld | Small natural body movement | It should feel real and immediate. Default for social |
| Slow zoom in | Lens tightens, camera does not travel | Building tension, leaning into what the person says |
| Slow zoom out | Lens widens | Showing the surroundings, making the person smaller |
| Crash zoom in | Very fast lens snap | Shock, sudden realisation, comedy, emphasis on one line |
| Crash zoom out | Fast snap wide | Revealing the absurd wider situation |
| Dolly in | Camera physically moves closer | Approaching something, more intimate than a zoom |
| Dolly out | Camera physically retreats | Leaving the person behind: defeat, isolation |
| Pan / whip pan | Camera rotates sideways from a fixed point; whip is the fast version | Following action, revealing something off-screen; whip for surprise |
| Tilt | Camera rotates up or down | Tall things, feet-to-head reveals |
| Tracking | Camera moves with the subject at the same speed | The viewer is in the action |
| Follow, over the shoulder | Camera behind the subject on their route | We see what they see; suspense |
| Reverse tracking | Camera moves backward in front of a walking subject | Walk and talk; locked on the face |
| Truck / slider | Camera slides sideways; slider is the short version | Walking alongside; a slow pass across a desk of paperwork |
| Push past | Camera moves forward past a foreground object | Entering a room, catching someone |
| Arc / orbit | Curve around the subject; orbit is the full circle | From behind round to the face; importance |
| Crane up | Camera rises | Ending a scene, revealing the surroundings |
| Drone push in / pull back | Aerial move toward or away | Establishing a house, a street, a neighbourhood |
| First person | Camera at the character's eye height | We are the homeowner, the buyer, the player |
| Time-lapse | Locked camera, time runs fast | Light, weather or a job changing over hours |

Source: [@dankieft](https://www.youtube.com/watch?v=7GWd4PV3hoA) · [aicameramovements.com](https://aicameramovements.com/)

## Operator behaviours for realism

Each one is written as something the person holding the camera does, with a cause. Combine two or three per clip.

| Behaviour | How to write it |
|---|---|
| Handheld | Continuous small hand tremor; when something happens the operator jerks back, then corrects the tilt |
| Crash zoom | Starts wide, fast focal-length snap to medium, slight overshoot, brief focus loss, settles sharp. No forward travel |
| Hidden camera | Operator behind a door or shelf, peeking through a gap, dark edge in the foreground, quiet speech |
| Whip pan | One rapid turn triggered by a sound, motion smear, one overshoot, one correction, the voice continues off-frame |
| Walking backward | Operator physically retreats in front of the subject with uneven footstep bob. Not a stationary zoom, not a smooth rig |
| Blocked frame | A passer-by or object crosses the lens, autofocus grabs it, then refocuses on the face |
| Exposure change | Dark room to bright outside: brief near-white wash, then the exposure settles |
| Focus hunt | During a slow zoom the autofocus hunts and snaps back. No dialogue during the hunt |

Source: [@dankieft](https://www.youtube.com/watch?v=2hJsvDSPWYM)

## Performance: feeling to behaviour

Pick the intensity first (subtle, medium, explosive). Then write the body changes in order and say what comes last (G15). Dan Kieft keeps 25 ready-made performances, from suspicion to rage, at [his emotion library](https://seedance-emotion-direction.vercel.app/).

| Instead of | Write |
|---|---|
| She is worried | Reads the letter twice, lips press together, thumb rubs the corner of the page |
| He is relieved | Long breath out, shoulders drop, he leans back against the counter, a short laugh he did not plan |
| She realises something | Stops mid-movement, reads the line again, mouth opens slightly, then looks straight at the lens |
| He is frustrated | Drops the pen, rubs both eyes with one hand, breathes out through the nose, pushes the paperwork away |
| She is angry | Jaw sets, she puts the cup down harder than needed, answers before he finishes |
| He is embarrassed | Looks at the floor, scratches the back of his neck, half smile |
| She is suspicious | Head tilts, eyes narrow, she takes half a step back and crosses her arms |
| He is shocked | Freezes mid-movement, eyebrows up, a beat of silence before any sound |

## Fix table

Change the one line that matches the symptom (G27).

| Symptom | Change |
|---|---|
| Face changes or looks too pretty | Add or strengthen the identity line: "do not recast, do not beautify". Check the sheet has one face. Restate identity anchors when the person re-enters |
| Studio look, over-lit | Character sheet on mid-grey, not white. Add "light only from the sources in the location image" |
| Plastic skin | Regenerate the sheet with pores and fine lines. Stay at draft resolution for social. Add grain in the edit |
| Speech rushed or overlapping | One line per beat. Fewer words or a longer clip. Check the speech budget |
| Wrong or drifting voice | Attach a voice reference per speaker and bind it as voice only. HappyWan: audio file, not video |
| Music or subtitles appear | "No music. No subtitles. Ambient sound only." |
| Camera does its own thing | One move per beat, named, tied to an event. Or "locked off, no movement, no reframing" |
| Unwanted slow motion | Add "real-time speed, no slow motion" and cut the slow part in the edit |
| Actions merge or the order is wrong | Timed beats instead of prose. Fewer events per beat |
| Things happen by themselves | Name it in exclusions: "the door must not open by itself" |
| Text on signs or labels is gibberish | Label close-up as authority plus the exact words typed in the prompt. Otherwise leave a clean plate and add the text in the edit |
| Extra people or props | Remove them from the location image. "No people beyond the named cast" |
| Two people move in sync | Give each a different action and timing |
| Long clip falls apart near the end | Split at about 15 seconds and chain with the last 3 seconds as reference |
| HappyWan adds a cut or spins the subject | "Generate single shot" on line one and in the negatives. Fewer angle changes. Or move this shot to Seedance 2.5 |
| HappyWan motion looks choppy | Boost 24 fps to 30 in post |

Seen in our own cinematics runs (Seedance 2.5 on Krea, Dec 2026, from [seedance-cinematic-ads](https://github.com/flyingdutchman101/seedance-cinematic-ads)):

| Symptom | Change |
|---|---|
| Extra words are spoken | Something other than a spoken line is in quotes. Quotes only around dialogue; describe stress and delivery without them |
| A lamp or window appears that should not be seen | The prompt named a light source "out of frame". Describe what the light does on the face and the room instead |
| A frozen second | A word that asks for nothing (waits, holds, stares). Write the small action that fills the time |
| A line starts late, or the sound is out of sync | Speech starts 0.5 to 1 second later than written. Open on a closed mouth and leave a second before the first word |
| Cuts land in the wrong place | Timing is approximate, up to a second late. Do not retake for this; take the cut points from the clip |
| A desk or prop sits in every wide shot | It is in the foreground of the plate. Make a plate with a clean foreground |
| The same failure three takes in a row | The clip asks for something the model does not do. Redesign the clip (G27) |

## Open questions: test before relying on

Where the sources disagree, or nobody here has checked. Each has a default. Settle one with two takes that differ in that one thing, then move the answer into a rule (G30).

| Question | Why it is open | Default until we test |
|---|---|---|
| Sound and speech markup: brackets or labelled lines? | ByteDance's guide and Dan Kieft use ( ) for music, < > for effects, { } for speech. Runway says labelled lines. Our cinematics runs used quotes and plain sentences | Labelled lines with quotes: `Speaker: "line."` and sound in plain sentences |
| How many words fit a second? | No vendor number. In our cinematics runs a six-word line took 1 to 1.5 seconds and started up to a second late, and above 4.5 words a second lines spilled into the next action | Plan about 2.5 words a second, one line per beat, a second of air before the first word |
| One camera move per beat, or per clip? | Runway and Dan Kieft: one per beat, two on beats over 4 seconds. Our cinematics skill: one per scene | One per beat. Fall back to one per clip when the camera misbehaves |
| Name the light source, or only its effect? | Guides say name the source and its direction. In our runs a window named as out of frame was drawn in frame, and lights that were in the picture were followed best | Name sources that may be seen. For unseen ones, describe only what the light does |
| Does a character sheet alone hold a face across clips? | Dan Kieft: yes, with a good sheet. Our runs: not across seven 480p drafts | Check identity on every take. Repeat the two identifying details in every prompt |
| Is a draft a fair test of realism? | Dan Kieft: drafts often look more real than finals. Our runs: faces are too small at 480p to judge | Judge blocking, timing, light and lines in the draft. Judge faces in the keeper |
| Does the Seedance-style block hold on HappyWan? | One creator's launch-day tests used identical prompts in both. There is no official HappyWan guide yet | Test the block unchanged, then switch to Alibaba's wording where HappyWan misreads it |
| What does a HappyWan draft cost, and can a draft be finished? | Not shown in any source we read | Read it off the tool and add it to the cost card |
| Does Krea offer HappyWan? | Krea's connector page lists Seedance 2.5, Kling, Veo and Wan 3.0, but was written before HappyWan launched | Check the model list in Krea before planning a shot on HappyWan. If it is missing, the shot goes to Seedance 2.5 |
| Are character sheets from ChatGPT's image generation good enough for realism? | House set-up uses it for stills. Dan Kieft and our own cinematics runs both saw skin patches from GPT Image sheets carry into the video, and switched to Seedream | Use it for plates, props and product sheets. Check faces on the first draft; if patches show, make that character sheet with Seedream on Krea |

## Music prompt (Suno)

Instrumental first, then remix with the style line and lyrics (G33).

```
STYLE: [genre blend] [lead instruments] [groove] [vocal style] [energy] [tempo range in bpm]

[Intro: sparse piano, room noise]
[Verse 1]
[lyrics]
[Bass enters, drums half-time]
[Chorus]
[lyrics]
[Outro: instruments drop out, reverb tail]
```

For an ad bed with no vocals, write only the style line plus arrangement cues, keep the mid range clear for the VO, and end on a tail the editor can fade (E7).
