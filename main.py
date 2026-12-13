import random

player1 = 0
player2 = 0

ladders = {
    3: 22,
    8: 30,
    20: 41,
    28: 84,
    50: 67,
}

snakes = {
    27: 5,
    40: 3,
    54: 31,
    66: 45,
    99: 12
}

print("WELCOME TO SNAKES AND LADDERS!")
print("--------------------------------")

while player1 < 100 and player2 < 100:
    # PLAYER 1 TURN
    input("Player 1, press Enter to roll the dice...")

    dice = random.randint(1, 6)

    print("Player 1 rolled:", dice)

    player1 = player1 + dice

    print("Player 1 position:", player1)

    #player 2 TURN
    input("Player 2, press Enter to roll the dice...")

    dice = random.randint(1, 6)

    print("Player 2 rolled:", dice)

    player2 = player2 + dice

    print("Player 2 position:", player2)

    print("--------------------------------")
    print("FINAL Positions:")
    print("Player 1 position:", player1)
    print("Player 2 position:", player2)
print("--------------------------------")
print("GAME OVER!")

if player1 >= 100:
    print("Player 1 wins!")
elif player2 >= 100:
    print("Player 2 wins!")