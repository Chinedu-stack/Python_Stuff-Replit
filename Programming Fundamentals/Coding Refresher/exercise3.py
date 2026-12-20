import random


def game_loop():
    correct_num = random.randint(1,100)
    correct = False
    counter = 0
    while not correct:
        correct = run_game(correct_num)
        counter += 1

    show_results(counter, correct_num)


def run_game(correct_num):
    guess = int(input("Enter guess: "))

    checking_output = check_num(guess, correct_num)


    if checking_output == "Correct":
        return True
    else:
        print(checking_output)
        return False


def check_num(guess, correct_num):
    if guess > correct_num:
        return "Too high"
        
    elif guess == correct_num:
        return "Correct"
    else:
        return "Too low"

def show_results(counter, correct_num):
    print(f"Success.You guessed in {counter} attempts. The number was {correct_num}!!!")

game_loop()