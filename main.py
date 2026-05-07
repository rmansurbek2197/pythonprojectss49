class Quest:
    def __init__(self, name, description, reward):
        self.name = name
        self.description = description
        self.reward = reward
        self.completed = False

    def complete(self):
        self.completed = True

class QuestManager:
    def __init__(self):
        self.quests = []

    def add_quest(self, quest):
        self.quests.append(quest)

    def remove_quest(self, quest):
        self.quests.remove(quest)

    def get_quests(self):
        return self.quests

class Player:
    def __init__(self, name):
        self.name = name
        self.quests = []

    def add_quest(self, quest):
        self.quests.append(quest)

    def remove_quest(self, quest):
        self.quests.remove(quest)

    def get_quests(self):
        return self.quests

class Game:
    def __init__(self):
        self.players = []
        self.quest_manager = QuestManager()

    def add_player(self, player):
        self.players.append(player)

    def remove_player(self, player):
        self.players.remove(player)

    def get_players(self):
        return self.players

    def add_quest(self, quest):
        self.quest_manager.add_quest(quest)

    def remove_quest(self, quest):
        self.quest_manager.remove_quest(quest)

    def get_quests(self):
        return self.quest_manager.get_quests()

def main():
    game = Game()
    player1 = Player("Player1")
    player2 = Player("Player2")
    game.add_player(player1)
    game.add_player(player2)
    quest1 = Quest("Quest1", "Description1", "Reward1")
    quest2 = Quest("Quest2", "Description2", "Reward2")
    game.add_quest(quest1)
    game.add_quest(quest2)
    player1.add_quest(quest1)
    player2.add_quest(quest2)
    print("Players:")
    for player in game.get_players():
        print(player.name)
    print("Quests:")
    for quest in game.get_quests():
        print(quest.name)
    print("Player1 Quests:")
    for quest in player1.get_quests():
        print(quest.name)
    print("Player2 Quests:")
    for quest in player2.get_quests():
        print(quest.name)
    quest1.complete()
    print("Quest1 completed:", quest1.completed)

if __name__ == "__main__":
    main()