import random
import time

POKEMON = ["BULBASAUR", "DUGTRIO","BUTTERFREE","SNORLAX"]
B_ATTACKS = ["VINE WHIP","TACKLE","SLEEP POWDER","RAZOR LEAF"]
B_DAMAGE = [5,10,5,10]
B_DRAW = ["","","","   __  ____","  /o |/\/\/\ ","  |   \/\/\/|","  \//     \//"]

D_ATTACKS = ["SAND ATTACK","SUCKER PUNCH","MUD SLAP","BULLDOZE"]
D_DAMAGE = [15,20,15,20]
D_DRAW = ["","","","      ___","  ___/o_o\___"," /o_o|   |o_o\ "," |   |   |   |"]

BF_ATTACKS = ["TAIL WHIP","WATER GUN","CONFUSION","WATER PULSE"]
BF_DAMAGE = [20,25,25,30]
BF_DRAW = ["","      . .","  ___ |_| ___"," /   \/ \/   \ "," \    | |    /"," /    | |    \ "," \___/\_/\___/"]

S_ATTACKS = ["EARTHQUAKE","ZEN HEADBUTT","HYPERBEAM","BODYSLAM"]
S_DAMAGE = [30,35,30,35]
S_DRAW = ["     /\_/\ ","    / o_o \ ","  __\_____/__"," / /  ___  \ \ ","|_|  <___>  |_|","   \_______/","    /_/  \_\ "]

P_ATTACKS = ["IRON TAIL","THUNDERBOLT","QUICK ATTACK","VOLT TACKLE"]
P_OPTIONS = ["FIGHT","RUN","BAG"]
P_DRAW = ["             ","             "," __     |\_/|"," \ \_   |o_o|","  \__ \/    |","     \  _  / ","      \/ \/  "]
P_hp = 90

HP = [70,90,95,110]
BAG = ["HEALTH POTION","POKEBALL","MASTERBALL","BERRIES"]

x=0
y=0
z=0

PARALYZE=False

P_faint = True
E_faint = True
CLEAR = '\033[1A'+'\x1b[2K'

print("You walk around in the tall grass.")
time.sleep(1)
print("There are four seperate paths to follow")
time.sleep(1)
print("As you look down each path, they seem to get progressively more eerie...")
time.sleep(1)
user_path = int(input("Which path will you follow? [1] [2] [3] [4]: "))
while user_path<1 or user_path >4:
    print("That's not a path!")
    time.sleep(.5)
    print(CLEAR*2,end="")
    user_path = int(input("Which path will you follow? [1] [2] [3] [4]: "))
user_path = user_path-1
time.sleep(1)
print("As you walk down the path, your PIKACHU gets startled...")
time.sleep(1)
print("You see the TALL GRASS rustling.")
time.sleep(1)
print("A WILD "+POKEMON[user_path]+" has appeared!")
time.sleep(1)


def Screen(P_hp, HP, user_path):
    print("________________________________________")
    print("   [PIKACHU]          ["+POKEMON[user_path]+"]    ")
    for i in range (7):
        print(P_DRAW[i],end="       ")
        if user_path ==0:
            print(B_DRAW[i])
        elif user_path ==1:
            print(D_DRAW[i])
        elif user_path ==2:
            print(BF_DRAW[i])
        else:
            print(S_DRAW[i])
    print("  HP["+str(P_hp)+"] LV.7         HP["+str(HP[user_path])+"] LV."+str((user_path+1)*3))
    print("________________________________________")


def P_ATTACKING(HP):
    PARALYZE=False
    dam = 0
    print("PIKACHU uses... ",end="")
    if P_ATTACKS[0] == user_attack:
        print(P_ATTACKS[0])
        dam = 20
    elif P_ATTACKS[1] == user_attack:
        print(P_ATTACKS[1])
        dam = 20
        PARALYZE= 1==random.randint(0,1)
    elif P_ATTACKS[2] == user_attack:
        print(P_ATTACKS[2])
        dam = 10
    elif P_ATTACKS[3] == user_attack:
        print(P_ATTACKS[3])
        dam = 15
    else:
        print("NOTHING")
    crit=1
    if random.randint(0,5)==5:
        dam = dam*1.5
        print("It was SUPER EFFECTIVE! ",end="")
    if PARALYZE==True:
        print(" "+POKEMON[user_path]+"is PARALYZED!",end="")
    print(POKEMON[user_path]+" took "+str(dam)+" damage!")
    HP[user_path] = HP[user_path] - dam
    return PARALYZE, HP[user_path]
    

def E_ATTACKING(P_hp):
    E_atk = random.randint(0,3)
    print(POKEMON[user_path]+" uses... ",end="")
    if user_path ==0:
        print(B_ATTACKS[E_atk])
        dam = B_DAMAGE[E_atk]
    elif user_path ==1:
        print(D_ATTACKS[E_atk])
        dam = D_DAMAGE[E_atk]
    elif user_path ==2:
        print(BF_ATTACKS[E_atk])
        dam = BF_DAMAGE[E_atk]
    else:
        print(S_ATTACKS[E_atk])
        dam = S_DAMAGE[E_atk]
    crit=1
    if random.randint(0,10)==10:
        dam = dam*1.5
        time.sleep(.5)
        print("It was SUPER EFFECTIVE",end=". ")
    time.sleep(.5)
    print("PIKACHU took "+ str(dam)+" damage!")
    P_hp = P_hp-dam
    return P_hp
    

def escape():
    chance=10*round(HP[user_path]/70)
    Run = random.randint(1,chance+1)
    Run = chance+1 ==Run
    return Run


def Bag(P_hp):
    catch = False
    if user_bag == "HEALTH POTION":
        P_hp +=50
        BAG.remove("HEALTH POTION")
        print("Pikachu heals 50 health!")
    elif user_bag == "POKEBALL":
        chance=10*round(HP[user_path]/70)
        catch = random.randint(1,chance+1)
        catch = chance+1 ==catch
        BAG.remove("POKEBALL")
        if catch == False:
            print("You failed to catch the WILD BULBASAUR!")
    elif user_bag == "MASTERBALL":
        chance=5*round(HP[user_path]/70)
        catch = random.randint(1,chance+1)
        catch = chance+1 ==catch
        BAG.remove("MASTERBALL")
        if catch == False:
            print("You failed to catch the WILD BULBASAUR!")
    elif user_bag == "BERRIES":
        P_hp +=30
        BAG.remove("BERRIES")
        print("Pikachu heals 30 health!")
    else:
        print("That's not an option! Turn SKIPPED!")
    return catch, P_hp


while E_faint == True and P_faint==True:
    Screen(P_hp,HP,user_path)
    time.sleep(.5)
    print("What will you do?")
    time.sleep(.5)
    user_choice = input(str(P_OPTIONS)+": ")

    if user_choice == P_OPTIONS[0]:
        user_attack = input(str(P_ATTACKS)+": ")
        PARALYZE, HP[user_path] = P_ATTACKING(HP)
        E_faint = HP[user_path]>0
        time.sleep(1)
        print(CLEAR*16,end="")
        if E_faint == False:
            x+=1
            break
    
    elif user_choice == P_OPTIONS[1]:
        Run = escape()
        if Run == True:
            break
        else:
            print("You and Pikachu Failed to escape!")
            time.sleep(1)
            print(CLEAR*14,end="")
    
    elif user_choice == P_OPTIONS[2]:
        user_bag = input(str(BAG)+": ")
        catch, P_hp = Bag(P_hp,)
        if catch ==True:
            z+=1
            break
        time.sleep(1)
        print(CLEAR*16,end="")
   
    else:
        print("That's not an option!")
        time.sleep(.5)
        print(CLEAR*13,end="")
        continue
 
        if PARALYZE!=True:
        Screen(P_hp,HP,user_path)
        time.sleep(.5)
        P_hp = E_ATTACKING(P_hp)
        P_faint = P_hp>0
        if P_faint == False:
            y+=1
            break
        time.sleep(1)
        print(CLEAR*13,end="")
    
    time.sleep(.5)
if x==1:
    print(POKEMON[user_path]+" FAINTED!")
    time.sleep(.5)
    print("PIKACHU gained "+ str(random.randint(50,100)) +" EXP!")
elif y==1:
    print("PIKACHU FAINTED!")
    time.sleep(.5)
    print("the WILD "+POKEMON[user_path]+" chases you out of the WILD GRASS.")
    time.sleep(.5)
    print("You narrowly manage to escape.")
elif z==1:
    print("You and PIKACHU captured a WILD "+POKEMON[user_path])
    time.sleep(.5)
    print("PIKACHU gained "+ str(random.randint(50,100)) +" EXP!")
else:
    print("You and PIKACHU ran away")
    time.sleep(.5)
    print("You narrowly manage to escape.")
    time.sleep(.5)
    print("PIKACHU gained "+str(random.randint(1,10))+ " EXP!")


