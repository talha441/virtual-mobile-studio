import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from virtualmobile import plan,validate_ram
class T(unittest.TestCase):
 def test_ram(self):self.assertEqual(validate_ram(16),16384)
 def test_plan(self):self.assertIn('-memory 4096',plan(ram_gb=4)['commands'][-1])
 def test_bad(self):
  with self.assertRaises(ValueError):validate_ram(32)
if __name__=='__main__':unittest.main()
