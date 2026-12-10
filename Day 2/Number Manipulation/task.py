from operator import truediv

bmi = 84 / 1.65 ** 2
print(bmi)

print(int(bmi)) #floors it (drops the decimals)

print(round(bmi)) # rounds up or down to nearest whole number

print(round(bmi, 2)) # rounds to the specific number of digits

Score = 0

# user scores a point
Score += 1
print(Score) #-= , *=, /= all work as well

# f-strings (cuts down on manual labor of inserting str)
print("Your score is " + str(Score))

score = 0
height = 1.0
is_winning = True

print(f"Your score is = {score}, Your height is = {height}. You are winning is {is_winning}")

