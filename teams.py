def manage_sports_teams(): #I definitely needed some help on this one

    try:
        with open("teams.txt", "r") as file:
            team_list = [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        print("Error: The file 'teams.txt' was not found.")
        return

    print("--- Original Teams List ---")
    print(team_list)
    print(f"Length of the list: {len(team_list)}\n")

    team_list.sort()
    print("--- Teams List in Alphabetical Order ---")
    print(team_list)
    print()

    print("--- Index of Specific Teams ---")
    try:
        print(f"Index of 'Arizona Cardinals (football)': {team_list.index('Arizona Cardinals (football)')}")
        print(f"Index of 'St. Louis Cardinals (baseball)': {team_list.index('St. Louis Cardinals (baseball)')}")
    except ValueError as e:
        print(f"Error finding index: {e}. The team may not be in the list.")
    print()

    print("--- Teams with the Same Name ---")
    from collections import Counter
    names_only = [team.split('(')[0].strip() for team in team_list]
    name_counts = Counter(names_only)
    duplicates = [name for name, count in name_counts.items() if count > 1]
    if duplicates:
        print(f"Duplicate team names: {', '.join(duplicates)}")
    else:
        print("No duplicate team names found.")
    print()

    west_coast_teams = team_list[6:10]
    west_coast_teams_dynamic = [team for team in team_list if any(city in team for city in ["San Francisco", "Los Angeles", "Seattle"])]
    print("--- West Coast Teams (sliced list) ---")
    print(west_coast_teams)
    print("--- West Coast Teams (list comprehension) ---")
    print(west_coast_teams_dynamic)
    print()

    new_team = "Oklahoma City Thunder (basketball)"

    for i, team in enumerate(team_list):
        if new_team < team:
            team_list.insert(i, new_team)
            break
    else:
        team_list.append(new_team)

    print("--- List after Adding Oklahoma City Thunder ---")
    print(team_list)
    print(f"New length of the list: {len(team_list)}\n")

if __name__ == "__main__":
    manage_sports_teams()