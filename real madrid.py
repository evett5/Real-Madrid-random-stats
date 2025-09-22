#Real Madrid Stats

real_madrid_players = [
    {"name": "Jude Bellingham", "position": "CAM", "jersey_number": 5,
     "appearances": 37, "goals": 23, "assists": 12, "shots_on_target": 45},

    {"name": "Vinícius Jr.", "position": "LW", "jersey_number": 20,
     "appearances": 38, "goals": 15, "assists": 10, "dribbles_completed": 120},

    {"name": "Rodrygo", "position": "RW", "jersey_number": 11,
     "appearances": 42, "goals": 12, "assists": 9, "dribbles_completed": 75}
]

names = [player['name'] for player in real_madrid_players]
print("Player Names:\n", names)

print()

positions = [player["position"] for player in real_madrid_players]
print("Player positions:\n",positions)

for player in real_madrid_players:
    if player["name"] == "Jude Bellingham":
        player['appearances'] += 1
        player['goals'] += 1
        player['assists'] += 1
        player['shots_on_target'] += 3

        print("\nUpdated stats for Bellingham:")
        print(f"Player Appearances: {player['appearances']}")
        print(f"New Goals: {player['goals']}")
        print(f"Assists: {player['assists']}")
        print(f"New Shots on target: {player['shots_on_target']}")
  
def calculate_averages(players):
    total_goals = sum(player["goals"] for player in players)
    total_assists = sum(player["assists"] for player in players)
    total_appearances = sum(player["appearances"] for player in players)
    total_shots = sum(player.get("shots_on_target", 0) for player in players)

    avg_goals = total_goals / len(players)
    avg_assists = total_assists / len(players)
    avg_appearances = total_appearances / len(players)
    avg_shots = total_shots / len(players) if "shots_on_target" in players[0] else None

    return {
        "average_goals": avg_goals,
        "average_assists": avg_assists,
        "average_appearances": avg_appearances,
        "average_shots_on_target": avg_shots,
        "player_count": len(players)
    }

averages = calculate_averages(real_madrid_players)
print("\nTeam Average Statistics:")
print(f"- Average Goals: {averages['average_goals']:.1f}")
print(f"- Average Assists: {averages['average_assists']:.1f}")
print(f"- Average Appearances: {averages['average_appearances']:.1f}")
print(f"- Average Shots on Target: {averages['average_shots_on_target']:.1f}")
print(f"- Players Analyzed: {averages['player_count']}")

