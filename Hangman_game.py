import random
words = ["apple", "banana", "cherry", "grapes", "orange"]
word = random.choice(words)
word_letters = list(word)
guessed = ["_"] * len(word)
attempts = 6
print("Hangman Game")
print("Guess the word:", " ".join(guessed))
while attempts > 0 and "_" in guessed:
    guess = input("Enter a letter: ").lower()
    if guess in word_letters:
        for i in range(len(word_letters)):
            if word_letters[i] == guess:
                guessed[i] = guess
        print("Good guess:", " ".join(guessed))
    else:
        attempts -= 1
        print(f"Wrong guess! Attempts left: {attempts}")
        print(" ".join(guessed))
if "_" not in guessed:
    print("Congrats! You guessed the word:", word)
else:
    print("Game Over! The word was:", word)