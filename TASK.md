# Task: short return times in the rig, and two lines in the sample settings

## Now
The rig (`rig.py`) uses short times. It keeps the other unit silent for about 14 s, then a little later for about 5 s, and
wants a copy soon after each return. The unit reads two settings for this (`contracts/unit.md`) that the rig does not set,
so their long defaults hold and no copy comes. The sample settings file does not name the two settings either.

## Do
1. `rig.py`: `MENV` also sets `UNIT_FAR_GONE` to `"3"` and `UNIT_FAR_COPY_EVERY` to `"5"`. Only `MENV`: `LAB` and `ENV` go to
   the hub too and stay as they are. Say in a short comment why both are needed.
2. `settings.env.example`: add one line for each of the two settings after the last one, in the form of the lines there:
   `NAME=default`, spaces, `# what it does` in one sentence. The value is the default from `contracts/unit.md`.
3. Add tests to `test_rig.py`: the case below, and that each of the two values alone is not enough for it.

## Measured by
- `unit_model.copies(rig.MENV, [(60, 74), (90, 96)], 200)` gives `[74.0, 96.0]` (now: `[]`).
- Every other entry of `LAB`, `ENV` and `MENV`, and every line now in the sample file, is unchanged.
- The tests already in `test_rig.py` pass unchanged. Hidden tests check all of this.

## Limits
- Edit `rig.py` and `settings.env.example` only between their `# [part 1]` and `# [end 1]` lines, and leave those lines as
  they are. Only these parts are taken over, so they may use nothing new from outside them.
- Besides these two, edit only `test_rig.py`. `unit_model.py` stays as it is.
