import random

def play():
    L_score = 0
    R_score = 0
    set_end = 0
    while set_end != 1:
        if random.choice([True, False]):
            L_score += 1
        else:
            R_score += 1
        print(L_score, "---", R_score)

        if (L_score >= 25 or R_score >= 25):
            if L_score == R_score and L_score >= 24:
                continue
            elif L_score > R_score and L_score - R_score >= 2:
                return "Left Team Wins"
            elif R_score > L_score and R_score - L_score >= 2:
                return "Right Team Wins"

end_game = True

while end_game == True:

    result = play()
    print(result)
    continue_game = input("Do you want to play another set? ")
    if continue_game == "y".lower():
        continue
    else:
        end_game = False

