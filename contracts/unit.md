# The unit that reads these settings (stand-in: `unit_model.py`)

A unit reads its settings from the environment when it starts. The rig starts each unit with `rig.MENV` and the hub with
`rig.ENV`. When the other unit is heard again after a silence, the unit copies its notes to it. Two settings decide when:

| variable | default | meaning |
|---|---|---|
| `UNIT_FAR_GONE` | 60 | seconds; only a silence longer than this counts as a return |
| `UNIT_FAR_COPY_EVERY` | 300 | seconds; the least time between two copies; a return inside it waits until it has passed |

Both hold a number as text, like the other settings. Used too: `UNIT_BEAT_EVERY` (default 5).

**`unit_model.copies(env, silences, length)`** gives the seconds at which a unit started with `env` copies its notes, when
the other unit says nothing during `silences`, a list of `(from, to)`.
Sample: `copies({}, [(100, 200)], 600)` gives `[200]`; `copies({}, [(100, 150)], 600)` gives `[]`.
