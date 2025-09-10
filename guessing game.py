import random
lower_bound=1
upper_bound=100
secret_number=random.randint(lower_bound,upper_bound)
count=0
while True:
    user_input=int(input("Guess the number : "))
    count=count+1
    if user_input >secret_number:
        print("Not correct choose a lower number")
    elif user_input == secret_number:
        print(f'yay you won in {count} tries')
        break
    else:
        print("Not correct choose a bigger number")
