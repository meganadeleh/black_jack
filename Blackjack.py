import art
import random


def calculate_score(hand):
    score = sum(hand)
    if score > 21 and 11 in hand:
        hand.remove(11)
        hand.append(1)
        score = sum(hand)
    return score


cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

game_active = True

while game_active:
    play = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
    if play == "n":
        game_active = False
        print("Come back again soon.")
        break
    else:
        print(20 * "\n")
        print(art.logo)

        my_card = [random.choice(cards), random.choice(cards)]
        computer_card = [random.choice(cards), random.choice(cards)]

        my_current_score = calculate_score(my_card)
        computer_current_score = calculate_score(computer_card)

        while True:
            print(f"Your cards: {my_card}, current score: {my_current_score}")
            print(f"Computers first card: {computer_card[0]}")

            if my_current_score == 21:
                print("Blackjack! You win!")
                break
            elif computer_current_score == 21:
                print("Computer has blackjack! You lose!")
                break
            elif my_current_score > 21:
                print("You lose!")
                break

            choose_another_card = input("Type 'y' to get another card, type 'n' to pass: ").lower()

            if choose_another_card == "y":
                my_card.append(random.choice(cards))
                my_current_score = calculate_score(my_card)
            else:
                break

        if my_current_score <= 21:
            while calculate_score(computer_card) < 17:
                computer_card.append(random.choice(cards))

            computer_current_score = calculate_score(computer_card)

            print(f"\nYour hand: {my_card}, final score: {my_current_score}")
            print(f"Computer's hand: {computer_card}, final score: {computer_current_score}")

            if computer_current_score > 21:
                print("Computer has bust! You win!")
            elif computer_current_score < my_current_score:
                print("You win!")
            elif computer_current_score > my_current_score:
                print("You lose!")
            elif computer_current_score == my_current_score:
                print("Draw!")
