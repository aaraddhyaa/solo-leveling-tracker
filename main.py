import json
import os

SAVE_FILE = "progress.json"





class Quest:
    def __init__(self, name, stat, xp_reward, frequency="daily"):
        self.name = name
        self.stat = stat
        self.xp_reward = xp_reward
        self.frequency = frequency
        self.completed = False

    def describe(self):
        status = "DONE" if self.completed else "OPEN"
        return f"[{status}] {self.name} (+{self.xp_reward} XP, {self.stat})"


class Player:
    def __init__(self, name):
        self.name = name
        self.rank = "E"
        self.level = 1
        self.xp = 0
        self.next_level_xp = 100
        self.stats = {
            "Strength": 10,
            "Vitality": 10,
            "Intelligence": 10,
            "Craft": 10,
            "Career": 10,
            "Charisma": 10,
            "Discipline": 10,
        }
        self.quests = []

    def add_quest(self, quest):
        self.quests.append(quest)
    def complete_quest(self, quest):
        if quest.completed:
           print(f"{quest.name} is already completed.")
           return
        quest.completed = True
        self.xp +=quest.xp_reward 
        self.stats[quest.stat] += quest.xp_reward // 5 

        while self.xp >= self.next_level_xp:
           self.level += 1
           self.next_level_xp += self.level * 100
           print(f"LEVEL UP! {self.name} reached Level {self.level}")   

    def show_status(self):
        print("SYSTEM ONLINE")
        print(f"Player: {self.name}")
        print(f"Rank: {self.rank}")
        print(f"Level: {self.level}")
        print(f"XP: {self.xp}")
        print()
        print("STATS")
        for stat, value in self.stats.items():
            print(f"{stat}: {value}")
        print()
        print("QUESTS")
        for quest in self.quests:
            print(quest.describe())
def save_progress(player):
    data = {
        "name": player.name,
        "rank": player.rank,
        "level": player.level,
        "xp": player.xp,
        "next_level_xp": player.next_level_xp,
        "stats": player.stats,
        "completed_quests": [
            quest.name for quest in player.quests if quest.completed
        ],
    }
    with open(SAVE_FILE, "w") as file:
        json.dump(data, file, indent=2)

def load_progress(player):
    if not os.path.exists(SAVE_FILE):
        return False

    with open(SAVE_FILE, "r") as file:
        data = json.load(file)

    player.name = data["name"]
    player.rank = data["rank"]
    player.level = data["level"]
    player.xp = data["xp"]
    player.next_level_xp = data["next_level_xp"]
    player.stats = data["stats"]

    for quest in player.quests:
        if quest.name in data["completed_quests"]:
            quest.completed = True

    return True     

def main():
    player = Player("Ava")
    player.add_quest(Quest("DSA practice", "Intelligence", 20))
    player.add_quest(Quest("AI/FDE deep work", "Craft", 25))
    player.add_quest(Quest("Body training", "Strength", 15))
    player.add_quest(Quest("Spanish practice", "Charisma", 10))
    player.add_quest(Quest("Weekly boss: ship a project", "Career", 50, "weekly"))
    loaded = load_progress(player)

    if not loaded:
        name = input("Enter your player name: ").strip()
        if name:
           player.name = name
    player.complete_quest(player.quests[0])
    player.complete_quest(player.quests[1])
    player.complete_quest(player.quests[2]) 
    player.complete_quest(player.quests[3])
    player.complete_quest(player.quests[4])
    player.complete_quest(player.quests[0])  # Attempt to complete an already completed quest
    player.show_status()
    save_progress(player)
    print("Progress saved.")


if __name__ == "__main__":
    main()