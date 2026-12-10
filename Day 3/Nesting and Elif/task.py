#nested if/else: we can check for multiple conditions inside if/else statements
#elif = add as many elif's as you want. continues to check user info
#print("Welcome to the rollercoaster!")
#height = int(input("What is your height in cm? "))

#if height >= 120:
 #  age = int(input("What is your age? "))
  #  if age <= 12:
   #     print("Please pay $5")
    #elif age <= 18:
     #   print("Please pay $7")
    #else:
     #   print("Please pay $12.")
#else:
 #   print("Sorry you have to grow taller before you can ride.")

print("Welcome to Suite Shots!")
party = int(input("How big is your party?"))

if party <= 9:
    print("Great! Your group will receive a bay when available.")
    duration = int(input("How long would you like to play? (in minutes)"))
    if duration < 60:
        print("I'm sorry, that time is not allowed. Parties must start for 1 hour and cannot exceed 3 hours.")
    elif duration < 120:
        print("Please pay $30")
    elif duration < 180:
        print("Please pay $60")
    elif duration == 180:
        print("Please pay $90")
    else:
        print("I'm sorry, that time is not allowed. Parties must start for 1 hour and cannot exceed 3 hours.")
else:
    print("Your group will need at least 2 bays! Please see an associate for further assistance.")
