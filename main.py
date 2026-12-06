#target 1
def h1(heading):
    width = len(heading)+4 
    return f"{ "=" * ((width))}\n{(heading.center(width))}\n{ "=" * ((width))}"
result = h1("NUMBER DETECTIVE")
print(result)
def h2(heading2):
    return f"Welcome, {heading2}"
result2 = h2("detective!")
print(result2)
def h3(heading3):
    return f"{heading3}"
result3= h3("Your mission awaits.")
print(result3)
#target 2 : 
playersname= input("What is your name? : ")
print("Hello,",playersname)
print("Your investigation begins now.")
#target 3 : 
def R1():
    import secrets
    secret_no = secrets.randbelow(100)+1
    print("I have selected a secret number.")
    print("Can you guess it?")
    #target 4 : 
    guess = int(input("enter your guess : " ))
    print("your guess is :" , guess)
    a = 1
    #target 6 : 
    while secret_no != guess:
        gap = guess - secret_no 
        if 1<= gap <=5:
            print("hot but close")
            guess = int(input("enter your guess : " ))
            a += 1
        elif -5<= gap <=-1:
            print("cold but close")
            guess = int(input("enter your guess : " ))
            a += 1
        elif guess > secret_no:
            print("hot")
            guess = int(input("enter your guess : " ))
            a += 1
        elif guess < secret_no:
            print("cold")
            guess = int(input("enter your guess : " ))
            a += 1
    else:
        print("congratulations! you have solved the mystery") 
    # target 7 : 
    print("Total attempts:" , a)
    return 

def R2():
    round_2 =input("do you want to play another round :" )
    while(round_2 != "yes" and  round_2 !="no"):
        round_2 = input("do you want to play another round :")
    return round_2
R1()
choice = R2()
while choice == "yes":
    R1()
    choice = R2()
else:
    print("THANKS FOR PLAYING THIS GAME!")
