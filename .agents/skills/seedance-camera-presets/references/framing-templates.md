# Framing templates

Focused reference for `seedance-camera-presets`. Read the entrypoint
([`../SKILL.md`](../SKILL.md)) for routing, brief-led choice, the Camera-block
output grammar, and guardrails; this catalog supplies the framing templates
and how to compose one with a move.

Framing places subjects in the frame and says how many are featured. Choosing
the right framing for a beat belongs to the shot-design skill's framing
reference; this section only words it. Name each subject and its screen side
as frame-left or frame-right so the model has positions to place (it reads
"her left" as the character's own side), and keep the foreground subject of an
over-the-shoulder or over-the-hip shot soft and unfeatured. These are
prompt-authoring heuristics, not verified model controls: check a 480p draft
before relying on one.

| Framing | Template |
|---|---|
| Single | `Single shot of <subject>, <shot size>, <angle>, with <subject> alone in the frame.` |
| Dirty single / over-the-shoulder | `Over-the-shoulder shot from behind <foreground character>: their shoulder and the back of their head sit soft and dark at frame-<left/right>, while <subject> is sharp and facing the camera, <shot size>.` |
| Over-the-hip | `Over-the-hip shot: the hip and hand of <foreground character> sit soft in the frame-<left/right> foreground, while <featured character> is sharp in the middle distance, <shot size>, <angle>.` Describe actual blocking; do not invent a height difference or change positions to fit the label. |
| Two-shot | `Two-shot: <A> frame-left and <B> frame-right, both fully in frame and in focus, <shot size>, <angle>.` |
| Three-shot | `Three-shot: <A> frame-left, <B> in the center and <C> frame-right, all in focus, <shot size>.` |
| Group shot | `Group shot of <group> arranged <layout>, with <front subject> nearest the camera, <shot size>.` |
| Point of view | `Point-of-view shot, first-person view from <character>'s eyes: the frame shows <what they see> and <the hands or limbs they would see>, <shot size>.` For an object, `Point-of-view shot from <object> as it <moves>`. Establish viewpoint through context; looker/reaction shots are optional and extra generated clips require authorization. |
| Insert | `Insert shot: <detail> fills the frame, <shot size>, <held or one named move>.` Add a face only when the beat needs it. |

## Composing framing with a move

A framing template supplies the featured subjects, their screen sides, the
shot size and the angle. When a move is also wanted, write the move first and
the framing clause after it, and state shot size and angle once:
`Use <move>, <framing clause without its own size and angle>, <angle>, <speed>.`
A framing-only block is allowed when the shot is held: end it with an explicit
static hold (`held static`) so the missing move is a recorded choice.

Example: `Use a slow push-in, over-the-shoulder shot from behind Ben: his
shoulder and the back of his head sit soft and dark at the left of the frame
while Marta is sharp and facing the camera, medium close-up, eye level, ending
on a static lock.`
