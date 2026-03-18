import random
easy_words=['apple','banana','orange','tiger','money','india']
medium_words=['mobile','monkey','laptop','notebook']
hard_words=['elephant','diamond','umbrella','computer','mountain']
print("welcome to the password guessing game")
print("choose a difficulty level: easy, medium or hard")

level=input("enter your level: " ).lower()
if level=='easy':
    secret=random.choice(easy_words)
elif level=='medium':
    secret=random.choice(medium_words)
elif level=='hard':
    secret=random.choice(hard_words)
else: 
    print("Invalid choice. Default choice is easy level")
    secret=random.choice(easy_words)

attempt=0
print("Guess the secret password : \n")
while True:
    guess=input("Enter your guess: \n").lower()
    attempt+=1
    if guess == secret:
        print(f"Congratulation ,You guess in {attempt} attempts ")
        break
    hint=""
    for i in range(len(secret)):
        if i<len(guess) and guess[i]==secret[i]:
            hint+=guess[i]
        else:
            hint+='_'

    print("The hint is :",hint)
print("Game Over....")