import main
import mainLib

def predict(code1, code2, minute=0, score1=0, score2=0):
    code1 = main.get_team(code1)
    code2 = main.get_team(code2)

    if not code1 or not code2:
        print("Invalid team.")
        return

    name1, rating1, form1 = list.teams[code1]
    name2, rating2, form2 = list.teams[code2]

    power1 = rating1 + form1 * 18
    power2 = rating2 + form2 * 18

    remaining = max(0.01, (90 - minute) / 90)
    diff = power1 - power2

    base_goals = 2.55
    xg1 = max(0.03, ((base_goals / 2) + diff / 430) * remaining)
    xg2 = max(0.03, ((base_goals / 2) - diff / 430) * remaining)

    win1 = draw = win2 = 0
    best_score = (score1, score2)
    best_prob = 0

    for add1 in range(8):
        for add2 in range(8):
            final1 = score1 + add1
            final2 = score2 + add2
            prob = main.poisson(add1, xg1) * mainLib.poisson(add2, xg2)

            if final1 > final2:
                win1 += prob
            elif final1 == final2:
                draw += prob
            else:
                win2 += prob

            if prob > best_prob:
                best_prob = prob
                best_score = (final1, final2)

    total = win1 + draw + win2

    p1 = win1 / total * 100
    pd = draw / total * 100
    p2 = win2 / total * 100

    print("\n=== Prediction ===")
    print(f"{code1} {name1}: {round(p1, 1)}%")
    print(f"Draw: {round(pd, 1)}%")
    print(f"{code2} {name2}: {round(p2, 1)}%")
    print(f"Most likely exact score: {name1} {best_score[0]}-{best_score[1]} {name2}")

    if p1 > pd and p1 > p2:
        print("Most likely result:", name1, "win")
    elif p2 > pd and p2 > p1:
        print("Most likely result:", name2, "win")
    else:
        print("Most likely result: Draw")

