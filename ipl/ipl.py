import random
import time
from package import commentry


# ---------------------- MAIN MATCH LOOP ----------------------
rematch = 'YES'

while rematch.upper() == 'YES':
    print("--------------------------------IPL--------------------------------\n")
    Team = ["CSK","MI","RCB","PBKS","DC","SRH","LSG","GT","KKR","RR"]

    Over = [0,1,2,3,4,6,"NoBall","Wide","Wicket"]
    p_team = input("Enter Your team :")
    p_team = p_team.upper()
    if p_team not in Team:
        print("Enter velid team from the tornament")
        continue
    else:
        try:
            totalover = int(input("Enter Total overs of match (By defult 20 overs): "))
        except:
            totalover = 20
            print(f"By defult {totalover} overs in match")
        else:
            if totalover == 1:
                print("It's a Super over")
            if totalover > 20 or totalover < 1:
               totalover = 20
            print(f"Total {totalover} overs in match")

        c_team = random.choice(Team)
        while c_team == p_team :
            c_team = random.choice(Team)

        print("\n-------------------------------------------------------------------")
        pitch = random.choice(["Batting", "Bowling", "Balanced"])
        weight = commentry.vanuee(p_team,c_team,pitch)
        print("-------------------------------------------------------------------")

        print(f"\n-------------------------> {p_team} VS {c_team} <------------------------\n")

        print(" TOSS TEM")

        t_ch = input("ENTER YOUR CHOICE (H/T): ").strip().upper()

        while t_ch not in ["H", "T"]:
            t_ch = input("Invalid choice! Enter H or T only: ").strip().upper()

        f_toss = random.choice(["H","T"])
        print("\nToss Result:", f_toss)

        p_choice = "" #For Bat and ball
        c_choice = ""
        if t_ch == f_toss :
            print(f"{p_team} Won the toss")
            p_choice = input("Enter Your choise BAT or BALL :").capitalize()
            print(f"{p_team} selected to {p_choice} first \n")
        else:
            print(f"{c_team} Won the toss")
            c_choice = random.choice(["Bat","Ball"])
            print(f"{c_team} selected to { c_choice} first \n")

        if p_choice == "Ball" or c_choice == "Bat":
            c_choice = "Bat"
            p_choice = "Ball"
        else:
            c_choice = "Ball"
            p_choice = "Bat"

        # initialize match variables
        p_over = []
        p_score = 0
        p_wicket = 0
        c_score = 0
        c_wicket = 0
        c_over = []
        freehit = False
        superover = True

        # FIRST and SECOND INNINGS loop inside while superover
        while superover:
            print("***************************FIRST INNINGS*****************************")
            # FIRST INNINGS
            for i in range(1,totalover+1):
                ball = 1
                sum_runs = 0
                print(f"{i} over")
                if p_choice == "Bat" :
                    while ball <= 6:
                        temp = random.choices(Over,weight)[0]
                        p_over.append(temp)
                        print(f"Ball {ball} : {temp}")
                       
                        # apply outcome for player batting
                        if temp in [1,2,3,4,6]:
                            p_score += temp
                            sum_runs += temp
                            ball += 1
                            freehit = False
                        elif temp == "Wide":
                            p_score += 1
                            sum_runs += 1
                        elif temp == "NoBall":
                            p_score += 1
                            sum_runs += 1
                            freehit = True
                        elif temp == 0:
                            ball += 1
                            freehit = False
                        elif temp == "Wicket":
                            if freehit:
                                ball += 1
                            else:
                                p_wicket += 1
                                ball += 1
                                freehit = False

                        if p_wicket == 10:
                            break
                        
                        commentry.commentry(temp)
                        time.sleep(0.2)

                        input()

                    print(f"{p_team} = {p_over}  : {sum_runs}  ")
                    print(f"\n{p_team} =  {p_score} / {p_wicket}")
                    runrate = (p_score / i) if i > 0 else 0
                    print(f"Runrate :{runrate} \n")
                    time.sleep(0.5)
                    p_over.clear()
                    if p_wicket == 10:
                        break
                else:
                    while ball <= 6:
                        temp = random.choices(Over,weight)[0]
                        c_over.append(temp)
                        print(f"Ball {ball} : {temp}")
                       
                        # apply outcome for computer batting
                        if temp in [1,2,3,4,6]:
                            c_score += temp
                            sum_runs += temp
                            ball += 1
                            freehit = False
                        elif temp == "Wide":
                            c_score += 1
                            sum_runs += 1
                        elif temp == "NoBall":
                            c_score += 1
                            sum_runs += 1
                            freehit = True
                        elif temp == 0:
                            ball += 1
                            freehit = False
                        elif temp == "Wicket":
                            if freehit:
                                ball += 1
                            else:
                                c_wicket += 1
                                ball += 1
                                freehit = False

                        if c_wicket == 10:
                            break
                        commentry.commentry(temp)
                        time.sleep(0.2)

                        input()

                    print(f"\n{c_team} =  {c_score} / {c_wicket}")
                    runrate = (c_score / i) if i > 0 else 0
                    print(f"Runrate :{runrate} \n")
                    time.sleep(0.5)
                    c_over.clear()
                    if c_wicket == 10:
                        break
            # possible pitch change
            pitchchange = random.choices(["Yes","No"], weights=[100,0])[0]
            if pitchchange == "Yes":
                print("*********************************************************************")
                # commentry.pitch_change(pitch)
                weight = commentry.pitch_change(pitch)
            # SECOND INNINGS
            print("**************************SECOND INNINGS*****************************")

            # reset some variables for second innings
            # Note: we will continue using p_score/c_score variables to mirror original style
            # target is what the first batting side scored
            if p_choice == "Bat":
                target = p_score
            else:
                target = c_score

            # second innings loop
            for i in range(1,totalover+1):
                ball = 1
                sum_runs2 = 0
                print(f"{i} Over")

                if c_choice == "Bat":
                    # computer batting second (player bowls)
                    while ball <= 6:
                        temp = random.choices(Over,weight)[0]
                        p_over.append(temp)
                        print(f"Ball {ball} : {temp}")
                        

                        if temp in [1,2,3,4,6]:
                            p_score += temp
                            sum_runs2 += temp
                            ball += 1
                            freehit = False
                        elif temp == "Wide":
                            p_score += 1
                            sum_runs2 += 1
                        elif temp == "NoBall":
                            p_score += 1
                            sum_runs2 += 1
                            freehit = True
                        elif temp == 0:
                            ball += 1
                            freehit = False
                        elif temp == "Wicket":
                            if freehit:
                                ball += 1
                            else:
                                p_wicket += 1
                                ball += 1
                                freehit = False

                        if p_score > c_score or p_wicket == 10:
                            break
                        commentry.commentry(temp)
                        time.sleep(0.2)
                        input()

                    print(f"\n{p_team} =  {p_score} / {p_wicket}")
                    runrate = (p_score / i) if i > 0 else 0
                    print(f"Runrate :{runrate} \n")
                    time.sleep(0.5)
                    p_over.clear()

                    if p_score > c_score or p_wicket == 10:
                        break

                else:
                    # player batting second
                    while ball <= 6:
                        temp = random.choices(Over,weight)[0]
                        c_over.append(temp)
                        print(f"Ball {ball} : {temp}")
                        commentry.commentry(temp)
                        time.sleep(0.2)

                        if temp in [1,2,3,4,6]:
                            c_score += temp
                            sum_runs2 += temp
                            ball += 1
                            freehit = False
                        elif temp == "Wide":
                            c_score += 1
                            sum_runs2 += 1
                        elif temp == "NoBall":
                            c_score += 1
                            sum_runs2 += 1
                            freehit = True
                        elif temp == 0:
                            ball += 1
                            freehit = False
                        elif temp == "Wicket":
                            if freehit:
                                ball += 1
                            else:
                                c_wicket += 1
                                ball += 1
                                freehit = False

                        if c_score > p_score or c_wicket == 10:
                            break
                        input()

                    print(f"\n{c_team} =  {c_score} / {c_wicket}")
                    runrate = (c_score / i) if i > 0 else 0
                    print(f"Runrate :{runrate} \n")
                    time.sleep(0.5)
                    c_over.clear()

                    if c_score > p_score or c_wicket == 10:
                        break

            # FINAL SCORE & RESULT
            print("++++++++++++++++++++++++++ FINAL SCORE +++++++++++++++++++++++++++++")
            if p_choice == "Bat" :
                print(f"\n{p_team} =  {p_score} / {p_wicket} ")
                print(f"{c_team} =  {c_score} / {c_wicket} ")
            else:
                print(f"\n{c_team} =  {c_score} / {c_wicket} ")
                print(f"{p_team} =  {p_score} / {p_wicket} ")
            print("\n----------------------------- RESULT ------------------------------")

            if p_score > c_score:
                if p_choice == "Bat" :
                    print(f"{p_team} won the game by {p_score - c_score} runs")
                else:
                    print(f"{p_team} won the game by {10 - p_wicket} wickets")
                superover = False
            elif c_score > p_score:
               if c_choice == "Bat" :
                    print(f"{c_team} won the game by {c_score - p_score} runs")
               else:
                    print(f"{c_team} won the game by {10 - c_wicket} wickets")
               superover = False
            else:
                print("Match Tied ")
                print("its time to super over")
                totalover = 1
                # reset scores for super over
                p_score = 0
                c_score = 0
                c_wicket = 0
                p_wicket = 0
            print("-------------------------------------------------------------------")
    rematch = input("Do you want to play next metch (YES/NO):")
