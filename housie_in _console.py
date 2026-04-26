import random
import os

def clear_screen():
    # Clears the console for a clean look
    os.system('cls' if os.name == 'nt' else 'clear')

def print_board(drawn_numbers):
    print("\n" + "="*35)
    print("       HOUSIE NUMBER BOARD")
    print("="*35)
    
    for i in range(1, 91):
        # If the number is drawn, mark it with [XX]
        if i in drawn_numbers:
            print(f"[{i:2}]", end=" ")
        else:
            print(f" {i:2} ", end=" ")
        
        # New line every 10 numbers to make a grid
        if i % 10 == 0:
            print()
    print("="*35)

def start_game():
    all_numbers = list(range(1, 91))
    random.shuffle(all_numbers)
    drawn_numbers = []

    for current_num in all_numbers:
        clear_screen()
        drawn_numbers.append(current_num)
        
        print_board(drawn_numbers)
        print(f"\n>>> CURRENT NUMBER: {current_num} <<<")
        print(f"Numbers Drawn: {len(drawn_numbers)}/90")
        
        choice = input("\nPress Enter for next number (or 'q' to quit): ").lower()
        if choice == 'q':
            break

    print("\nGame Over! Thanks for playing.")

if __name__ == "__main__":
    start_game()