import unittest
from guess_the_word import EX4Game


class TestGameLogic(unittest.TestCase):
    def test_check_guess_correct_letter(self):
        self.assertTrue(check_guess("cat", "c"))

    def test_check_guess_incorrect_letter(self):
        self.assertFalse(check_guess("cat", "f"))

    def test_update_display(self):
        self.assertEqual(update_display("cat", ["c"], "c__"))


if __name__ == '__main__':
    unittest.main()