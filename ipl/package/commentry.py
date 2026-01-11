import random
import datetime
comment = {
    0 : ["Ball bahot tezz , batman ne achhe se defence kiya",
        "Achhi line or length , batman beat dot run",
        "Koi run nahi",
        "kharab ball but bats man ne leave kiya",
        "Behtareen gain, batsman ne roka… koi run nahi!",
        "Dot ball! Pressure badhta ja raha hai.",
        "Zabardast length! Batsman ball ko samajh nahi paya.",
        "Yeh tight bowling hai, run nikalna mushkil!"],
    1 : ["Bat man ne ek run chura liya",
         "Achhi ball sirf ek run",
         "cut kiya  or ek run",
         "achhe batman ki nisani 1 run se strik rotate kiye",
         "Ek run araam se le liya!",
         "Halke haath se khela, aur ek run!",
         "Tez bhaag kar single pura!",
         "Strike rotate kar diya, ek run!"],
    2 : ["Achhi runing between the wicket do run",
         "gape me gai filder mojud do run milenge",
         "Do run, achchi running!",
         "Field me gap mila, aasani se do run!",
         "Badiya placement, dono run complete!",
         "Dono batsman ke beech shandar talmel!"],
    3 : ["Teen run! Kamal ki running!",
        "Lambi chase… aur wo teen run le gaye!",
        "Misfield ka fayda, teen run!",
        "Boundary roki gayi, par teen run mil gaye!"],
    4 : ["Chaar run!!! Kya zabardast shot!",
         "Boundary! Aankhon se jaise nikal gayi ball!",
         "Cover drive… CHAAAR RUN!",
         "Shot!!! Seedha boundary line paar!",
         "Sidha khaila tir sarmma jaye char run ke liye",
         "catch ka chance tha kiya miss or char run",
         "ye char run bhari padenge boss"],
    6 : ["Chhakkaaa!!! Ball hawa me gayi aur seedhe crowd me!",
         "Massive SIX!! Baller ke hosh udd gaye!",
         "Yeh toh stadium ke bahar gaya lagta hai!",
         "Saaf shot! Ek aur chhakka score board par!",
         "Sidha baller k sir ke upar se chhe run",
         "Bouncer ball , pull shot , chhe run"],
    "Wide" : ["Wide ball! Bowler par pressure badh raha hai.",
              "Yeh bahut door tha… umpire ka haath failta hua!",
              "Off stump se kaafi door… wide sign!",
              "Wide delivery… run free mil gaya!",
              "ball batsmen ki pahoch se bahar wide"],
    "NoBall" : ["No Ball!! Aur free hit mil gaya!",
                "Foot overstep! No ball bulaya umpire ne.",
                "Bouncer height se upar… No Ball!",
                "Bowler se galti! No ball ke saath ek run!",
                "Bowler ne kiya over stape noball mili free hit"],
    "Wicket" : ["OUTTT!!! Kya jabar catch liya!",
                "Bowled!!! Stumps bikhar gaye!",
                "Edge laga… aur slip ne pakad liya! WICKET!",
                "Hawa me utha diya… fielder ke haath me seedha! OUT!",
                "Batman charo khane chitt clean bowld",
                "ball hava me niche filder or ye catch",
                "Batman ko bheja pavelion ki taraf"]
}

def commentry(event):
    if event in comment:
        line = random.choice(comment[event])
        print(line)

vanue = {
        "CSK" : "M.A Chidambarm Stadium",
        "MI"  : "Wankhede Stadium",
        "RCB" :"M.Chinnaswamy Stadium",
        "DC"  :"Arun Jaitley Stadium",
        "GT"  :"Narendra Modi Stadium",
        "KKR" : "Eden Gardens",
        "LSG" : "BRSABV Ekana Cricket Stadium",
        "PBKS": "PCA New Stadium",
        "SRH" : "Rajiv Gandhi intl. Cricket Stadium",
        "RR"  : "Sawai Mansingh Stadium"
    }
def vanuee(p_team,c_team,pitch):
     Ground = [vanue[p_team], vanue[c_team]]
     choice = random.choice(Ground)
     print("Vanue :",choice)
     print(datetime.date.today())
     # global pitch
     if choice == vanue[p_team]:
            print(f"Home ground of {p_team}")
     else:
            print(f"Home ground of {c_team}")

     if pitch == "Batting":
            weight =[10,15,12,10,20,18,5,5,2]
            print("Hard rock pitch hai swing k chances kam hai spin ko thodi madad mil sakti hai , batting k liye badhiya pitch hai")
     elif pitch == "Bowling":
            weight = [30,10,6,4,6,3,5,5,20]
            print("its an green pitch , swing k chances hai, Balling k liye badhiya pitch hai")
     else:
            weight =[20,15,10,8,10,8,5,5,8]
            print("Balanced pitch hai bat or ball dono k liye thik")
     return weight

def pitch_change(pitch):
     if pitch == "Batting":
               weight = [30,10,6,4,6,3,5,5,20]
               print("Hawa me nami k chalte pitch me badlav mil sakte hai ,wicket girne ki sambhavna badh gai hai")
     elif pitch == "Bowling" or pitch == "Balanced":
               weight =[10,15,12,10,20,18,5,5,2]
               print("sukhi hava chalne ki vajah se pith me sakhti aayi batting team k liye achhi bat hai")
     return weight