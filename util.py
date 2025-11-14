import sys

def getInput(choices: list[str]) -> int:
    print("\nPlease choose an option:")
    print("-------------------------")
    for i, choice in enumerate(choices, 1):
        print(f"  {i}. {choice}")
    print(f"  0. Exit")
    print("-------------------------")

    max_choice = len(choices)
    
    while True:
        try:
            raw_input = input(f"Enter your choice (0 to {max_choice}): ")
            choice_number = int(raw_input)
            if choice_number == 0:
                sys.exit("Good Bye! ")
            elif 0 <= choice_number <= max_choice:
                return choice_number
            else:
                print(f"\nError: The number {choice_number} is out of range.")
                print(f"Please enter a number between 1 and {max_choice}.\n")
                
        except ValueError:
            print(f"\nError: Invalid input '{raw_input}'.")
            print("Please enter a whole number corresponding to your choice.\n")

def getRangeInput(inputText: str, min_val: int, max_val: int) -> int:
   
    if min_val > max_val:
        min_val, max_val = max_val, min_val

    while True:
        try:
            raw_input = input(f"\n{inputText} ({min_val} to {max_val}): ")
            
            input_number = int(raw_input)
            
            if int(min_val) <= int(input_number) <= int(max_val):
                return input_number
            else:
                print(f"\nError: The number {input_number} is out of range.")
                print(f"Please enter a number between {min_val} and {max_val}.\n")
                
        except ValueError:
            print(f"\n❌ Error: Invalid input '{raw_input}'.")
            print("Please enter a whole number.\n")
        except EOFError:
            print("\nInput stream closed. Exiting.")
            sys.exit(1)