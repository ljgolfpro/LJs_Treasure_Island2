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
warning = input("The journey will be difficult. "
                "Do you wish to continue? \n Type Y or N\n")
if warning == "Y" or warning == "y":
    print("You barely made it to shore. As you stumble on the beach you find a map. "
          "You follow the path.")
    turn_1 = input('As you wander in, the path disappears, '
                   'but you can either go right up the mountain'
                   ' or left through the trees.\n '
        'Where do you want to go? \n Type "Right" or "Left"\n')
    if turn_1 == "Right" or turn_1 == "right":
        print("Look out! As you take your first step up the mountain, "
              "a massive rock slide covers you up. GAME OVER")
    elif turn_1 == "Left" or turn_1 == "left":
        print("You wander through the thick forrest to find a clearing with a clear lake.")
        print("There seems to be an island in the middle.")
        turn_2 = input(' Type "Search" to look for a way to cross.'
                       ' \n Type "Swim" to swim to the island.\n')
        if turn_2 == "Swim" or turn_2 == "swim" or turn_2 == "SWIM":
            print("You start off strong, but the distance is too much "
                  "and an angry pack of salmon finds you. GAME OVER")
        elif turn_2 == "Search" or turn_2 == "search" or turn_2 == "SEARCH":
            print("After walking the shore for a time, you find a boat!")
            print("You wonder if it starts.")
            turn_3 = input("Do you try and start the engine? \n Type Y or N\n")
            if turn_3 == "Y" or turn_3 == "y":
                print("BOOM! The engine was old and the gas was volatile. GAME OVER")
            elif turn_3 == "N" or turn_3 == "n":
                print("Wise choice, who knows how long it's been sitting. "
                      "Plus there's an oar right next to it.")
                print("You row your way to the island. On it, you find a house.")
                turn_4 = input("Do you try and go in the house? \n Type Y or N\n")
                if turn_4 == "N" or turn_4 == "n":
                    print("Without entering, there isn't much else to do. "
                          "You die of boredom. GAME OVER")
                elif turn_4 == "Y" or turn_4 == "y":
                    print("It's unlocked!")
                    print("You open the front door to find 3 more doors. "
                          "A RED door, a BLUE door and a YELLOW door.")
                    turn_5 = input('Which door do you open? '
                                   '\n Type "RED", "BLUE" or "YELLOW"\n')
                    if turn_5 == "RED" or turn_5 == "red" or turn_5 == "Red":
                        print("BOOM! You triggered the booby trap. GAME OVER")
                    elif turn_5 == "BLUE" or turn_5 == "blue" or turn_5 == "Blue":
                        print("ROAR! A pack of hungry beast get you. GAME OVER")
                    elif turn_5 == "YELLOW" or turn_5 == "yellow" or turn_5 == "Yellow":
                        print("CONGRATULATIONS! You've done it! "
                              "You've found the treasure. GAME OVER")
                    else:
                        print("Sorry, incorrect input. GAME OVER")
                else:
                    print("Sorry, incorrect input. GAME OVER")
            else:
                print("Sorry, incorrect input. GAME OVER")
        else:
            print('Sorry, incorrect input. GAME OVER')
    else:
        print('Sorry, incorrect input. GAME OVER')
elif warning == "N" or warning == "n":
    print("GAME OVER")
else:
    print("Sorry, incorrect input. GAME OVER")




