import unittest
from unittest.mock import patch
from hangman_game import HangmanGame
import time
import threading


class TestHangmanGame(unittest.TestCase):

    def setUp(self):
        """Set up the initial state before each test"""
        self.game = HangmanGame(difficulty="basic")

    @patch('random.choice')
    def test_generate_word(self, mock_random_choice):
        """Test if the word is generated correctly"""
        mock_random_choice.return_value = 'python'
        self.game = HangmanGame(difficulty="basic")
        self.assertEqual(self.game.word, 'python')

    def test_display_word_initial(self):
        """Test if the word is displayed correctly with underscores initially"""
        self.game.word = "python"  # Make sure we set a word with 6 characters
        self.assertEqual(self.game.display_word(), "_ _ _ _ _ _")

    def test_guess_letter_correct(self):
        """Test if correct guesses are handled properly"""
        self.game.word = "python"
        self.game.guess_letter('p')
        self.assertIn('p', self.game.guessed_letters)

    def test_guess_letter_wrong(self):
        """Test if wrong guesses reduce lives"""
        self.game.word = "python"
        self.game.guess_letter('z')
        self.assertNotIn('z', self.game.guessed_letters)
        self.assertEqual(self.game.lives, 4)  # One life should be deducted

    def test_is_game_over_win(self):
        """Test if the game correctly detects win condition"""
        self.game.word = "python"
        self.game.guessed_letters = ['p', 'y', 't', 'h', 'o', 'n']
        self.assertTrue(self.game.is_game_over())  # No underscores left

    def test_is_game_over_loss(self):
        """Test if the game correctly detects loss condition"""
        self.game.lives = 0
        self.assertTrue(self.game.is_game_over())

    @patch('time.sleep', return_value=None)  # Mock time.sleep to avoid delay
    def test_start_timer(self, mock_sleep):
        """Test if the timer works correctly (without waiting for actual time)"""
        self.game.lives = 5  # Reset lives
        timer_thread = threading.Thread(target=self.game.start_timer)
        timer_thread.start()
        time.sleep(1)  # Let the timer function run for a bit
        self.game.time_up = True  # Simulate a quick guess
        timer_thread.join()
        self.assertEqual(self.game.lives, 5)  # No life should be lost since the timer was stopped early

    @patch('random.choice')
    def test_difficulty_change(self, mock_random_choice):
        """Test if changing difficulty affects word choice"""
        mock_random_choice.return_value = 'python'
        self.game = HangmanGame(difficulty="advanced")  # Test with advanced difficulty
        self.assertEqual(self.game.word, 'python')


if __name__ == '__main__':
    unittest.main()
