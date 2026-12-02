import unittest
from firmware import FW_REFERENCE


class TestG80eFirmware(unittest.TestCase):

    def test_radar(self):
        self.assertIn(
            b'\xf1\x00RGev SCC FHCUP      1.00 1.01 99110-JI010         ',
            FW_REFERENCE[("fwdRadar", 0x7d0, None)]
        )

    def test_camera_original(self):
        self.assertIn(
            b'\xf1\x00RG3EMFC  AT USA LHD 1.00 1.01 99211-JI010 210419',
            FW_REFERENCE[("fwdCamera", 0x7c4, None)]
        )

    def test_camera_current(self):
        self.assertIn(
            b'\xf1\x00RG3EMFC  AT USA LHD 1.00 1.02 99211-JI010 220614',
            FW_REFERENCE[("fwdCamera", 0x7c4, None)]
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
