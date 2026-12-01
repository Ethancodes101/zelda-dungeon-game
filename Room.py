class Room:
    """
    Represents the room the player enters within the game
    Stores room info and has get methods for attributes
    """
    def __init__(self, name, enemy_damage):
        """
        Initialises a room with a name and enemy damage value
        """
        self.__name = name
        self.__enemy_damage = enemy_damage

    def get_name(self):
        """
        Return the room's name
        """
        return self.__name

    def get_enemy_damage(self):
        """
        Return the room's enemy damage
        """
        return self.__enemy_damage

    