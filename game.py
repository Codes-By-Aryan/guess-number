from browser import document
import random

secret_number = random.randint(1, 100)
attempts = 0


def check_guess(event):
    global attempts

    guess_input = document["guess"].value

    if guess_input == "":
        document["message"].text = "Please enter a number!"
        return

    guess = int(guess_input)

    if guess > secret_number:
        document["message"].text = "Lower number please"
        attempts += 1

    elif guess < secret_number:
        document["message"].text = "Higher number please"
        attempts +=1

    else:
        document["message"].text = (
            f"🎉 Correct! You guessed the number "
            f"{secret_number} in {attempts} attempts."
        )

        document["btn"].disabled = True
        document["guess"].disabled = True

    document["attempts"].text = f"Attempts: {attempts}"


document["btn"].bind("click", check_guess)
