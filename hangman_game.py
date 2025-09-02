import random
import time
import threading

class HangmanGame:
    def __init__(self, difficulty="basic"):
        self.difficulty = difficulty
        self.word = self.generate_word()
        self.lives = 5
        self.guessed_letters = []
        self.timer_duration = 15  # seconds
        self.time_up = False

    def generate_word(self):
        """Generate a random word or phrase"""
        words = ["python", "hangman", "test", "development"]
        phrases = ["hello world", "python programming", "unit testing"]
        return random.choice(words if self.difficulty == "basic" else phrases)

    def display_word(self):
        """Display the word with underscores for unguessed letters"""
        return " ".join([letter if letter in self.guessed_letters else "_" for letter in self.word])

    def guess_letter(self, letter):
        """Process a letter guess by the player"""
        if letter in self.word:
            self.guessed_letters.append(letter)
            return True
        else:
            self.lives -= 1
            return False

    def is_game_over(self):
        """Check if the game is over, either by running out of lives or winning"""
        return self.lives == 0 or "_" not in self.display_word()

    def start_timer(self):
        """Start the countdown timer and update the remaining time"""
        self.time_up = False  # Reset the time_up flag each time
        start_time = time.time()

        while time.time() - start_time < self.timer_duration:
            if self.time_up:  # If the player guesses in time, break the timer
                break
            remaining_time = self.timer_duration - int(time.time() - start_time)
            # Print remaining time and overwrite the previous line
            print(f"Time left: {remaining_time} seconds", end='\r', flush=True)
            time.sleep(1)

        if not self.time_up:  # If the time ran out and no guess was made
            self.lives -= 1
            print(f"\nTime's up! A life has been deducted. Lives left: {self.lives}")
            print(f"Word: {self.display_word()}")  # Display the current progress

    def play(self):
        """Main game loop"""
        print("Welcome to Hangman!")
        while not self.is_game_over():
            print("\nCurrent Word: ", self.display_word())
            
            # Start the timer in a separate thread
            timer_thread = threading.Thread(target=self.start_timer)
            timer_thread.start()

            # Prompt for input
            guess = input("Guess a letter: ").lower()

            # Stop the timer thread if player guesses within the time
            self.time_up = True
            timer_thread.join()

            # If the guess is valid
            if not guess.isalpha() or len(guess) != 1:
                print("Please enter a valid single letter.")
                continue

            if not self.guess_letter(guess):
                print(f"Wrong guess! Lives left: {self.lives}")

            if self.is_game_over():
                break

        if self.lives == 0:
            print(f"Game Over! The word was: {self.word}")
        else:
            print(f"Congratulations! You guessed the word: {self.word}")

# This ensures the game starts when the script is run
if __name__ == '__main__':
    game = HangmanGame(difficulty="basic")  # You can change difficulty here
    game.play()
