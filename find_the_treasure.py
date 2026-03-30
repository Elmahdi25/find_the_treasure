print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
left_right = str(input("Do you wish to go left or right? ").lower()).strip()
if left_right != "left":
    print("You fell into a hole 🕳️. Game Over.💀")
else:
    print("You've come to a lake 🌊. There is an island 🏝️ in the middle of the lake.")
    wait_swim = str(input('Type "Wait" to wait for a boat 🛶. Type "Swim" to swim across 🏊‍♀️.').lower()).strip()
    if wait_swim != "wait":
        print("Attacked by DINOSAUR 🦕. GAME OVER. 💀")
    else:
        print("You arrive at the island unharmed. There is a house with 3 doors 🚪.")
        door = str(input("One red 🔴, one white  ⚪ and one blue 🔵. Which colour do you choose?")).lower().strip()
        if door == "red":
            print("Burned by fire 🔥. GAME OVER.💔")
        elif door == "blue":
            print("Eaten by Beasts 🦁. GAME OVER.💔")
        elif door == "white":
            print("Congrats 🎉. You win 🏆")
        else:
            print("You chose a door that doesn't exist. GAME OVER.💔")