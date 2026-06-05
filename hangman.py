
import random

from typer import clear
import art
import words
print(art.logo)
lives = 6

chosen_word = random.choice(words.word_list)
display = []
word_length = len(chosen_word)
for x in range(word_length):
    display+= "_"
print(f"The solution is {chosen_word}.")
end_of_game = False
while not end_of_game:
    guess = input("guess a letter\n").lower()
    clear()
    if guess in display:
        print(f"You've already guessed {guess}.")
    for position in range(word_length):
        letter = chosen_word[position]
        if letter == guess:
            display[position] = letter
    if guess not in chosen_word:
        print(f"You guessed {guess}, that's not in the word. You lose a life.")
        lives -= 1
        if lives == 0:
            end_of_game = True
            print("You lose.")
    print("".join(display))       
    if "_" not in display:
        end_of_game = True
        print("You win.")
    print(art.stages[lives])
