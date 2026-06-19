import lib
import list

def update_ratings_from_live_matches():
    matches = lib.returnLib.fetch_live_matches()
    used = 0

    for m in matches:
        if m["state"] != "post":
            continue

        c1 = lib.returnLib.get_team(m["code1"])
        c2 = lib.returnLib.get_team(m["code2"])

        if not c1 or not c2:
            continue

        s1, s2 = m["score1"], m["score2"]
        r1, r2 = list.teams[c1][1], list.teams[c2][1]

        expected1 = 1 / (1 + 10 ** ((r2 - r1) / 400))

        if s1 > s2:
            actual1 = 1
        elif s1 < s2:
            actual1 = 0
        else:
            actual1 = 0.5

        margin = abs(s1 - s2)
        k = 22 + margin * 4
        change = round(k * (actual1 - expected1))

        list.teams[c1][1] += change
        list.teams[c2][1] -= change

        used += 1

    print(f"(Used{lib.websource}) Updated ratings from {used} completed matches.")

def use_live_match():
    matches = lib.returnLib.fetch_live_matches()

    if not matches:
        print("No live matches found.")
        return

    print("\n=== Daily Matches Matches ===")

    for i, m in enumerate(matches):
        print(f"{i + 1}. {m['code1']} {m['name1']} {m['score1']}-{m['score2']} {m['name2']} {m['code2']} | {m['status']}")

    try:
        pick = int(input("\nPick match number: ")) - 1
        m = matches[pick]

        minute = int(input("Minute (0 for pre-match): "))

        lib.predictLib.predict(m["code1"], m["code2"], minute, m["score1"], m["score2"])

    except Exception as e:
        print("Bad input:", e)

def manual_match():
    a = input("First team: ")
    b = input("Second team: ")

    try:
        minute = int(input("Minute (0 for pre-match match): "))
        s1 = int(input("First team current score: "))
        s2 = int(input("Second team current score: "))
    except ValueError:
        minute, s1, s2 = 0, 0, 0

    lib.predictLib.predict(a, b, minute, s1, s2)

def list_teams():
    print("\nTeams:")
    for code in sorted(list.teams):
        print(f"{code} = {list.teams[code][0]}")

def main():
    print("Loading live/recent World Cup data...")
    update_ratings_from_live_matches()

    while True:
        print("\n=== FWC Predictor ===")
        print("1 = Pick live/recent match")
        print("2 = Manual prediction")
        print("3 = List teams")
        print("4 = Refresh live data")
        print("5 = Quit")

        choice = input("Pick: ").strip()

        if choice == "1":
            use_live_match()
        elif choice == "2":
            manual_match()
        elif choice == "3":
            list_teams()
        elif choice == "4":
            update_ratings_from_live_matches()
        elif choice == "5":
            break
        else:
            print("Invalid.")

if __name__ == "__main__":
    main()