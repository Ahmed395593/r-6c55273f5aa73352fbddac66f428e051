import unittest
import rig, unit_model

class Rig(unittest.TestCase):
    """These pass before and after the change."""
    def test_no_silence_no_copy(self):
        self.assertEqual(unit_model.copies(rig.MENV, [], 120), [])

    def test_the_units_wait_longer_than_the_hub(self):
        self.assertGreater(float(rig.MENV["UNIT_CHANGEOVER_AFTER"]), float(rig.ENV["UNIT_CHANGEOVER_AFTER"]))

class ShortReturnTimes(unittest.TestCase):
    SILENCES = [(60, 74), (90, 96)]

    def test_a_copy_soon_after_each_return(self):
        self.assertEqual(unit_model.copies(rig.MENV, self.SILENCES, 200), [74.0, 96.0])

    def test_each_value_alone_is_not_enough(self):
        for name in ("UNIT_FAR_GONE", "UNIT_FAR_COPY_EVERY"):
            env = {k: v for k, v in rig.MENV.items() if k != name}
            with self.subTest(without=name):
                self.assertNotEqual(unit_model.copies(env, self.SILENCES, 200), [74.0, 96.0])

if __name__ == "__main__":
    unittest.main()
