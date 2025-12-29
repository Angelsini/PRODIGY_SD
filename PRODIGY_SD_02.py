import random
n=random.randint(0,100)
def numbers(n,m):
    if n==m:
        return "The guess is correct!"
    elif n<m:
        return "The guess is larger than the random number!"
    elif n>m:
        return "The guess is smaller than the random number!"
def game():
    global n
    count=0
    while True:
        m=int(input("Enter the number to be guessed:"))
        a=numbers(n,m)
        print(a)
        count+=1
        if a == "The guess is correct!":
            break
    print("The number of attempts it took to win the game:", count)
game()