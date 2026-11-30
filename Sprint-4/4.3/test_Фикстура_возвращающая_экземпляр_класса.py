import pytest


class Player:
    def __init__(self):
        self.players = {}

    def add_name_and_lvl_player(self, name, lvl):
        self.players[name] = lvl


@pytest.fixture
def new_player():
    player = Player()
    player.add_name_and_lvl_player("Gandalf", 99)

    return player
