def main():
    import random
    capitals = {
        'Alabama': 'Montgomery', 'Alaska': 'Juneau', 'Arizona': 'Phoenix',
        'Arkansas': 'Little Rock', 'California': 'Sacramento', 'Colorado': 'Denver',
        'Connecticut': 'Hartford', 'Delaware': 'Dover', 'Florida': 'Tallahassee',
        'Georgia': 'Atlanta', 'Hawaii': 'Honolulu', 'Idaho': 'Boise',
        'Illinois': 'Springfield', 'Indiana': 'Indianapolis', 'Iowa': 'Des Moines',
        'Kansas': 'Topeka', 'Kentucky': 'Frankfort', 'Louisiana': 'Baton Rouge',
        'Maine': 'Augusta', 'Maryland': 'Annapolis', 'Massachusetts': 'Boston',
        'Michigan': 'Lansing', 'Minnesota': 'Saint Paul'
    }
    
    correct = 0
    incorrect = 0
    
    
    print('Welcome to the State Capitals Game!')
    print("Type 'quit' at any time to end the game.\n")

    while True:
        state = random.choice(list(capitals.keys()))
        answer = input(f"What is the capital of {state}? ").strip()

        if answer.lower() == 'quit':
            break

        if answer.lower() == capitals[state].lower():
            print("Correct!\n")
            correct += 1
        else:
            print(f"Incorrect. The capital of {state} is {capitals[state]}.\n")
            incorrect += 1

    print(f"Game Over! You got {correct} correct and {incorrect} incorrect.")

if __name__ == '__main__':
    main()