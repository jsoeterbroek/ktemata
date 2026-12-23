import sys
import types
import unittest

# INA219.py imports smbus at load time; a fake bus lets it run without hardware.
REGISTERS = {}


class FakeBus:
    def __init__(self, bus):
        pass

    def read_i2c_block_data(self, addr, reg, n):
        v = REGISTERS.get(reg, 0)
        return [v >> 8, v & 0xFF]

    def write_i2c_block_data(self, addr, reg, data):
        REGISTERS[reg] = data[0] << 8 | data[1]


sys.modules.setdefault("smbus", types.SimpleNamespace(SMBus=FakeBus))
from INA219 import INA219  # noqa: E402


class ShuntScaleTests(unittest.TestCase):
    def setUp(self):
        REGISTERS.clear()

    def reading(self, shunt_ohm, current_raw, power_raw):
        sensor = INA219(i2c_bus=2, addr=0x41, shunt_ohm=shunt_ohm)
        REGISTERS[0x04], REGISTERS[0x03] = current_raw, power_raw
        return sensor.getCurrent_mA(), sensor.getPower_W()

    def test_stock_shunt_keeps_vendor_scale(self):
        current, power = self.reading(0.1, 520, 377)
        self.assertAlmostEqual(current, 52.0)
        self.assertAlmostEqual(power, 0.754)

    def test_default_measured_shunt_reads_five_times_higher(self):
        sensor = INA219(i2c_bus=2, addr=0x41)
        self.assertEqual(sensor.shunt_ohm, 0.02)
        current, power = self.reading(0.02, 520, 377)
        self.assertAlmostEqual(current, 260.0)
        self.assertAlmostEqual(power, 3.77)

    def test_calibration_register_unchanged(self):
        INA219(i2c_bus=2, addr=0x41)
        self.assertEqual(REGISTERS[0x05], 4096)

    def test_bad_shunt_rejected(self):
        with self.assertRaises(ValueError):
            INA219(shunt_ohm=0)


if __name__ == "__main__":
    unittest.main()
