import random
secret = random.randint(1,50)
lives = 5

print("welcome to number guessing game")
print("you have to guess the secret number between 1 to 50, you have 5 attempts")
guess = int(input("enter your guess: "))
while 5 > 0:
    guess = int(input("enter your guess: ")) 
    if guess == secret:
        print("you've guessed it right!, you win!")
    else:
        lives = lives- 1
        if guess > secret:
            print("too high")
        else:
            print("too low!")    

        if lives > 0:
            print("remaining lives: ")
            for i in range(lives):
                print("❤️")  
            print()
        else:
            print(" no lives left")        
        if lives == 0:
           print("game over! you lose")
           print("the secret number was: ", secret)

