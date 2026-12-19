import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('cpu-list-mask.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_examples(self):
        self.check(['0,2-4'], '', '0x1d')
        self.check(['3-2'], '', None)
        self.check(['0,0'], '', '0x1')

if __name__ == '__main__':
    unittest.main()
