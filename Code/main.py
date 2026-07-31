from game import Game

game = Game()

while True:

    action = input("> ")

    if action == "quit":
        break

    response = game.play(action)

    print(response)