import unittest
import rig, unit_model

class Rig(unittest.TestCase):
    """These pass before and after the change."""
    def test_no_silence_no_copy(self):
        self.assertEqual(unit_model.copies(rig.MENV, [], 120), [])

    def test_the_units_wait_longer_than_the_hub(self):
        self.assertGreater(float(rig.MENV["UNIT_CHANGEOVER_AFTER"]), float(rig.ENV["UNIT_CHANGEOVER_AFTER"]))

if __name__ == "__main__":
    unittest.main()
