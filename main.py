from Player import Player
from Game import Game
from Room import Room

player = Player("Ethan")
rooms = [Room("Goblin Room", 10), Room("Skeleton Room", 20), Room("Boss Room", 50)]
game = Game(player, rooms)
game.start()