"""Stand-in for a unit (read only): when it copies its notes, by contracts/unit.md. No waiting, no network."""

def copies(env, silences, length):
    beat, gone, every = (float(env.get(k, d)) for k, d in
                         (("UNIT_BEAT_EVERY", 5), ("UNIT_FAR_GONE", 60), ("UNIT_FAR_COPY_EVERY", 300)))
    out, waiting, heard, t = [], False, 0.0, 0.0
    while t <= length:
        if not any(a <= t < b for a, b in silences):
            waiting, heard = waiting or t - heard > gone, t
        if waiting and (not out or t - out[-1] >= every):
            out.append(t)
            waiting = False
        t = round(t + beat, 3)
    return out
