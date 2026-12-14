# Name: Grant Tanski
# Date: 2026-12-11
# Program: Team list from input
# Description: User inputs three player names. Program puts in list, prints team on one line with commas between.

team = []

for player in range(3):
    player = str(input("Player name: "))
    team.append(player)

print("Team: " + ", ".join(team))