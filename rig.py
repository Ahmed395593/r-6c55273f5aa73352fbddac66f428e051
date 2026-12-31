"""Settings of the test rig: two units and a hub on one machine, with short timers."""
import os
W = os.environ.get("RIG_DIR", "/tmp/rig")
# [part 1]
LAB = dict(RIG_AUTO_UPDATE="0", UNIT_BEAT_EVERY="1", UNIT_CHANGEOVER_AFTER="8", UNIT_MIN_SWITCH_GAP="10",
           UNIT_SELF_STOP="6", UNIT_HANDBACK_HOLD="15")
ENV = dict(os.environ, **LAB, UNIT_NOTES_REPO=W + "/copy.git")
# the units wait longer than the hub's own changeover time (as in production: hub 60 s, units 1200 s)
MENV = dict(ENV, UNIT_CHANGEOVER_AFTER="20", UNIT_NOTES_AGAIN="5",
            # the rig silences the other unit for seconds only: a return must count that soon (FAR_GONE) and
            # a second copy must be allowed that soon after the first (FAR_COPY_EVERY)
            UNIT_FAR_GONE="3", UNIT_FAR_COPY_EVERY="5")
# [end 1]
