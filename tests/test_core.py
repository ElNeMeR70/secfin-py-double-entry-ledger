import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertTrue(core.is_balanced([('DR', 5000), ('CR', 4850), ('CR', 150)]))
if __name__=='__main__': unittest.main()
