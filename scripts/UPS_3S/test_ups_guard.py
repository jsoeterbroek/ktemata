import unittest

from ups_guard import Guard, Reading, parse_args

DISCHARGE = -800.0


class GuardTests(unittest.TestCase):
    def test_shuts_down_only_after_the_hold_time_below_the_threshold(self):
        g = Guard(9.9, 60)
        self.assertEqual(g.update(Reading(9.8, DISCHARGE), 0), "low")
        self.assertEqual(g.update(Reading(9.7, DISCHARGE), 59), "low")
        self.assertEqual(g.update(Reading(9.7, DISCHARGE), 60), "shutdown")

    def test_one_reading_at_the_threshold_resets_the_count(self):
        g = Guard(9.9, 60)
        g.update(Reading(9.8, DISCHARGE), 0)
        self.assertEqual(g.update(Reading(9.9, DISCHARGE), 30), "ok")
        self.assertEqual(g.update(Reading(9.8, DISCHARGE), 40), "low")
        self.assertEqual(g.update(Reading(9.8, DISCHARGE), 99), "low")
        self.assertEqual(g.update(Reading(9.8, DISCHARGE), 100), "shutdown")

    def test_charging_never_shuts_down_and_resets_the_count(self):
        g = Guard(9.9, 60)
        g.update(Reading(9.5, DISCHARGE), 0)
        self.assertEqual(g.update(Reading(9.5, 500), 30), "charging")
        self.assertEqual(g.update(Reading(9.5, 500), 500), "charging")
        self.assertEqual(g.update(Reading(9.5, DISCHARGE), 501), "low")

    def test_idle_low_pack_counts_as_not_charging(self):
        g = Guard(9.9, 0)
        self.assertEqual(g.update(Reading(9.5, 5), 0), "shutdown")

    def test_saturated_current_reading_does_not_matter(self):
        g = Guard(9.9, 10)
        g.update(Reading(9.6, -3200), 0)
        self.assertEqual(g.update(Reading(9.6, -3200), 10), "shutdown")

    def test_remaining_seconds(self):
        g = Guard(9.9, 60)
        self.assertEqual(g.remaining_s(5), 0)
        g.update(Reading(9.8, DISCHARGE), 0)
        self.assertEqual(g.remaining_s(45), 15)

    def test_rejects_thresholds_outside_the_3s_range(self):
        with self.assertRaises(ValueError):
            Guard(8.5)
        with self.assertRaises(ValueError):
            Guard(12.0)


class CommandLineTests(unittest.TestCase):
    def test_defaults(self):
        a = parse_args([])
        self.assertEqual((a.i2c_bus, a.address, a.threshold_v, a.hold_s), (1, 0x41, 9.9, 60))
        self.assertFalse(a.dry_run)

    def test_hex_address_and_bus(self):
        a = parse_args(["--i2c-bus", "2", "--address", "0x40"])
        self.assertEqual((a.i2c_bus, a.address), (2, 0x40))

    def test_bad_threshold_exits(self):
        with self.assertRaises(SystemExit):
            parse_args(["--threshold-v", "13"])

    def test_shunt_default_and_bad_value(self):
        self.assertEqual(parse_args([]).shunt_ohm, 0.02)
        with self.assertRaises(SystemExit):
            parse_args(["--shunt-ohm", "0"])


if __name__ == "__main__":
    unittest.main()
