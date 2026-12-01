class Player:
    """
    Represents the player character within the dungeon game.
    Stores player information and manages player health
    """

    def __init__(self, name):
        """
        Initialises a player with a name and health value
        """
        self.__name = name
        self.__health = 100

    def get_name(self):
        """
        Returns the player's name
        """
        return self.__name

    def get_health(self):
        """
        Returns the player's current health
        """
        return self.__health

    def take_damage(self, damage):
        """
        Reduces player health based on the amount dealt to them
        """
        self.__health -= damage

    def is_dead(self):
        """
        Returns true or false based on if player is dead.
        (if health is 0 or less)
        """
        return self.__health <= 0