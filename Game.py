class Game:
    """
    Represents the game 
    Stores player info and a room list
    Methods used to move room and check if game is finished
    """
    def __init__(self, player, rooms):
        """
        Initialises the game storing the player and the room list
        """
        self.__player = player
        self.__rooms = rooms
        self.__current_room_index = 0

    def get_current_room(self):
        """
        Returns the current room
        """
        room = self.__rooms[self.__current_room_index]
        return room

    def move_to_next_room(self):
        """
        Moves the player to the next room
        """
        self.__current_room_index += 1

    def is_finished(self):
        """
        Checks to see if the game is finished
        """
        if (self.__current_room_index) == len(self.__rooms):
            return True
        else:
            return False

    def start(self):
        """
        Runs the game until the player dies or the dungeon is completed
        """
        while not(self.__player.is_dead()) and not(self.is_finished()):
            room = self.get_current_room()
            print(f"Entering {room.get_name()}")
            room_damage = room.get_enemy_damage()
            print(f"Room damage: {room_damage}")
            self.__player.take_damage(room_damage)
            print(f"Health remaining: {self.__player.get_health()}\n")
            self.move_to_next_room()
        if self.__player.is_dead():
            print("Game Over!")
        else:
            print("Victory!")