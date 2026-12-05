# Worked repairs

Focused reference for `seedance-shot-design`. Read [the entrypoint](../SKILL.md)
for the procedure and the variety rules.

All cases are **hypothetical**. The failure descriptions are simulated editorial
judgments drawn from recurring prompt shapes, not measured generation outcomes.
The alternatives below are proposals, not coverage quotas. Preserve source
locks, actual blocking and purposeful wide shots. Extra generated clips need
authorization; a repeated frame or equal duration is not itself a defect.

## Equal-length size ladder with no move or light change

- **Brief:** A 12-second kitchen scene. A mother opens the door, her son peeks
  out from behind a visiting aunt and taps the door frame, and she smiles.
- **Initial prompt shape:** Shot 1 (0-3 s) wide shot of the room. Shot 2 (3-6 s)
  medium shot at the door. Shot 3 (6-9 s) medium two-shot. Shot 4 (9-12 s) wide
  shot. One lighting sentence at the top: "soft late-afternoon daylight".
- **Simulated failure:** The handle and tap are obscured at the chosen scale,
  and the cut leaves too little time to register the smile.
- **Hypothesis:** Coverage and timing hide the event; equal lengths and
  eye-level stillness are not the cause by themselves.
- **Smallest repair:** Keep the four beats and plan them with two declared
  sources (the window at screen-left, the front door that opens at about 5 s) and
  uneven lengths. Shot a (3.0 s): high wide, slow crane down, window sun from
  camera-left. Shot b (2.5 s): medium close-up, slow push-in to the handle, the
  same window sun. Shot c (3.5 s, the turn): low close-up held static on the boy,
  contre-jour from the open door with window fill on his face. Shot d (3.0 s):
  medium, slow drift right to the mother's smile, window sun with a warm rim from
  the door.
- **Tradeoff:** More facts for the model to honor in 12 seconds. One primary move
  per shot, one room and two fixed sources keep the plan within what a clip can
  hold.
- **Acceptance:** The handle, tap and smile are readable in their intended
  order and no shot invents a light source. Equal lengths or a held alternative
  can pass without a turn marker.

## A recorded axis that never reaches the shots

- **Brief:** A seven-clip animated family piece. `project.md` records the camera
  axis as `agent_confirmed`: "low, object-eye-level camera, gentle dolly and
  crane moves, one tracking move in the escape".
- **Initial prompt shape:** Each clip lists "overhead close-up", "medium shot",
  "medium close-up" and no move.
- **Simulated failure:** The stance is promised once and absent from every shot,
  so the footage has the sizes without the promised dolly, crane or tracking, and
  the overhead views contradict the low-camera axis.
- **Hypothesis:** The axis lived in the brief and nothing required the shot
  lines to carry it.
- **Smallest repair:** Add `axis_carry` to each scene plan. Assign the dolly,
  crane and tracking moves to named shots, and the tracking move to the escape
  clip only. Where a clip needs an overhead view the axis excludes, record a
  scene override with its reason.
- **Tradeoff:** Fewer free choices per shot; the stance becomes testable.
- **Acceptance:** Every move in the confirmed axis appears on a named shot, or
  the scene override says why it does not.

## Restrained brief that is still varied

- **Brief:** A naturalistic supermarket ad, 12 seconds. The client wants calm,
  unforced camera work and real-looking light. A shopper meets a neighbor in the
  freezer aisle. The shopper says {Hey, you finally came!} and the neighbor
  answers {Wouldn't miss it.}
- **Initial prompt shape:** "Hold a steady medium shot at eye level" for the whole
  clip, with "natural light".
- **Simulated failure:** The neighbor's recognition cannot be seen behind the
  shopper at the chosen camera side.
- **Hypothesis:** Occlusion, not the held frame itself, hides the response.
- **Smallest repair:** Keep restrained energy and declare two sources: cool light
  from the freezer doors above the aisle, and warm shop-floor fill. Shot a (4 s):
  medium two-shot at eye level, very slow drift left to right, the shopper's line
  inside it, freezer light from camera-left. Shot b (4.5 s, the turn): over-the-
  shoulder on the neighbor, slow push-in, the answer inside it, the same freezer
  light now from camera-right because the camera crossed to the other side of the
  pair. Shot c (3.5 s): eye-level close-up on the shopper's smile held static as a
  `contrast_hold` after the push, warm floor fill rising on her face.
- **Tradeoff:** More cuts than a single hold; every move stays slow, and each
  line sits inside one shot with room for the late start of speech.
- **Acceptance:** Recognition and both lines remain readable with the requested
  calm, without requiring changes of size, angle or key side. For this fictional English exchange only,
  words / 2.2 plus 1 s onset and 0.4 s tail is a provisional planning estimate,
  not a rejection threshold. Measured or native-language-informed delivery
  determines fit; retime or split if needed, without rewriting approved text.

## Dialogue scene whose moves hide the lips

- **Brief:** Two siblings argue across a dinner table, 14 seconds. The key line
  lands near the 9 second mark.
- **Initial prompt shape:** A whip pan between speakers on each line, and one
  global light sentence.
- **Simulated failure:** The whip pans land during speech, so the lips and the
  line are hard to read.
- **Hypothesis:** Large moves were spent on the shots that need readable
  performance.
- **Smallest repair:** Move the variety into size, angle and key side. Use an
  over-the-shoulder and two singles with quiet pushes, put the one fast move in
  a short insert before the key line, and light both speakers from the same
  declared dinner lamp seen from opposite camera sides.
- **Tradeoff:** Less kinetic feel; clearer speech and a visible power shift.
- **Acceptance:** Words, speaking assignments and the key response are readable.
  A fast moving alternative may also pass; reduced speed is a remedy for this
  simulated occlusion, not a speech rule. No new light source is invented.

## A 30-second spot written as one pass

- **Brief:** A 30-second cinematic ad for a hair-care product: a rider crosses a
  rain-soaked neon city at night and arrives with her hair still flowing.
- **Initial prompt shape:** One 30-second prompt with nine timestamped beats
  (street, traffic, rain, close-up, product, wind, arrival, smile, pack shot),
  one global "cinematic lighting" sentence and no camera move per beat.
- **Simulated failure:** The arrival is rushed and the product event is unclear;
  the piece loses its intended audience response.
- **Hypothesis:** Too many beats per clip, no per-shot camera or light, and no
  image built to land.
- **Possible repair:** Choose natural clip boundaries for travel and arrival
  within authorization, without a fixed sequence count. One option: a low tracking shot beside the
  wheel through puddles, then a crash zoom onto her eyes under the helmet
  visor, magenta sign light from frame-right, rain in the foreground, the
  street receding behind. A standout image is optional
  (her hair lifting against a wall of signs). The
  pack shot and all copy are post layers.
- **Tradeoff:** Separate generations add cost and assembly work; obtain
  authorization before adding clips.
- **Acceptance:** Travel and arrival read as one intended experience within
  30 seconds. Lens, camera and light serve it; no duration or `wow` quota.

## A fast move that uncovers new space

- **Brief.** An illustrator wants a quick reveal of a clock behind a wooden
  partition. The clock is fully hidden in the opening medium shot.
- **Direction.** Start with the near partition occupying the right third. On
  the ticking cue, track right past the edge. The partition sweeps left faster
  than the clock on the distant wall. Ease to a stop when its face fills the
  center and hold for the hands to register. Keep the window behind it fixed.
- **Source choice.** The current view contains no clock. Use a selected angle
  that already sees it if a cut serves the beat. Otherwise the caller needs
  an authorized take with the traveling viewpoint. If an existing wide already
  contains the clock and the brief only needs a punch-in, a crop can work.
  Keep that wide's hash, time range, crop path and landing in the edit record.
- **Test.** The reviewer can identify the near edge, the moment it clears,
  the clock's first readable frame and the settled view.

## A paper fold that has to stay attached

- **Brief.** A conservator opens a folded certificate in a shallow tray.
  The audience must see the dry, unprinted reverse before the seal appears.
- **Direction.** Hold a three-quarter insert on the folded certificate. The
  crease runs across the far side of the sheet. The near edge of the upper
  flap faces the lens, and the lower sheet's left edge rests on the tray.
  The right thumb presses the lower-left corner against the tray. The left
  index finger lifts the upper flap at its free near edge. The flap rotates
  about the crease, shows the pale reverse and rests on the tray. The seal
  appears on the exposed inside face of the lower sheet. Keep the fold, the
  anchored corner and both hand positions visible through the change.
- **If cutting.** Match the crease direction, same paper edges and left-hand
  grip in the second angle. The landed flap and exposed seal are the exit
  state. A disappearing edge, free-floating flap or a seal on the reverse
  changes the action the audience sees.
