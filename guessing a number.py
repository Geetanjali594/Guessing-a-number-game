import random

print("Guess the number from 1 to 100")

while True:
    comp_guess = random.randint(1, 100)
    print("\nI've picked a number, try to guess it!")
    
    while True:
        # 1. Get input as a STRING first
        user_input = input("Guess the number: ")

        # 2. Check if it's a digit BEFORE converting to int
        if not user_input.isdigit():
            print("That's not a valid number. Please enter digits only.")
            continue
        
        # 3. Now convert to int safely
        cust_guess = int(user_input)

        # 4. Check the range (replacing 'not in')
        if cust_guess < 1 or cust_guess > 100:
            print("Invalid number! Please stay between 1 and 1000.")
            continue

        # 5. Check the guess (This must stay inside the inner loop!)
        if cust_guess == comp_guess:
            print("YOU WON!")
            break 
        elif cust_guess < comp_guess:
            print("Your guess is low")
        else:
            print("Your guess is high")

    # 6. Ask to play again (This is outside the inner loop)
    should_continue = input("Do you want to play again? (y/n): ").lower()
    if should_continue == 'n':
        print("Thank you for playing")
        break
