import turtle
import pandas
from correct_guess import CorrectGuess
from win_text import WinText
screen = turtle.Screen()
screen.title("U.S.States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

# def get_mouse_click_coor(x, y):
#     print(x, y)
#
# turtle.onscreenclick(get_mouse_click_coor)

data = pandas.read_csv("50_states.csv")
correct_guess = CorrectGuess(data)
states_data = data.state
correct_count = 0
already_guesses = []
playing = True
while playing:
    if correct_count == 0:
        answer_state = screen.textinput(title="Guess the State",
                                        prompt="What's another state's name?").title()
    else:
        answer_state = screen.textinput(title=f"{len(already_guesses)}/50 Correct",
                                        prompt="What's another state's name?").title()
    if answer_state == "Exit":
        not_guessed_state = [state for state in states_data if state not in already_guesses]

        df = pandas.DataFrame(not_guessed_state)
        df.to_csv("learn.csv")
        break
    for state in states_data:
        if answer_state == state and answer_state not in already_guesses:
            already_guesses.append(answer_state)
            print(already_guesses)
            guessed_state = data[states_data == state]
            name = guessed_state["state"].values[0]
            x_position = guessed_state["x"].values[0]
            y_position = guessed_state["y"].values[0]
            correct_guess.create_correct_guess(name, (x_position, y_position))
            correct_count += 1
            break
    if len(already_guesses) == 50:
        print("Close game")
        playing = False
        win_text = WinText()



turtle.exitonclick()