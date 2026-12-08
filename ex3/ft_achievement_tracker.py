import random


def gen_player_achievements() -> set[str]:
    achievements = [
        "First Steps",
        "Boss Slayer",
        "Master Explorer",
        "Treasure Hunter",
        "Crafting Genius",
        "World Savior",
        "Sharp Mind",
        "Collector Supreme",
        "Speed Runner",
        "Untouchable",
        "Strategist",
        "Survivor",
        "Unstoppable",
        "Hidden Path Finder"
    ]

    player_achievements: set[str] = set()

    total = random.randint(5, 9)

    while len(player_achievements) < total:
        random_achievement = random.choice(achievements)
        player_achievements.add(random_achievement)

    return player_achievements


print("=== Achievement Tracker System ===")
print()

players: dict[str, set[str]] = {
    "Alice": gen_player_achievements(),
    "Bob": gen_player_achievements(),
    "Charlie": gen_player_achievements(),
    "Dylan": gen_player_achievements()
}

for player_name in players:
    print(
        f"Player {player_name}: "
        f"{players[player_name]}"
    )

print()

all_achievements: set[str] = set()

for achievements in players.values():
    all_achievements = all_achievements.union(achievements)

print(
    f"All distinct achievements: "
    f"{all_achievements}"
)

print()

common_achievements: set[str] = players["Alice"]

for achievements in players.values():
    common_achievements = (
        common_achievements.intersection(achievements)
    )

print(
    f"Common achievements: "
    f"{common_achievements}"
)

print()

for player_name in players:

    other_players_achievements: set[str] = set()

    for other_name in players:

        if other_name != player_name:
            other_players_achievements = (
                other_players_achievements.union(
                    players[other_name]
                )
            )

    unique_achievements = (
        players[player_name].difference(
            other_players_achievements
        )
    )

    print(
        f"Only {player_name} has: "
        f"{unique_achievements}"
    )

print()

for player_name in players:

    missing_achievements = (
        all_achievements.difference(
            players[player_name]
        )
    )

    print(
        f"{player_name} is missing: "
        f"{missing_achievements}"
    )
