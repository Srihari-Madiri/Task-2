def main():
    # Initialize total spent to 0
    total = 0
    
    # Loop to continuously get expense amounts
    while True:
        user_input = input("Enter expense (or 'quit' / 'exit' to finish): ").strip()
        
        # Stop loop if user types 'quit' or 'exit'
        if user_input.lower() in ['quit', 'exit']:
            break
            
        # Check if input is a valid number before converting (prevents ValueError crash)
        try:
            expense = float(user_input)
            total = total + expense
        except ValueError:
            print("Invalid input! Please enter a number or 'quit' to exit.")
            
    # Output final total spent
    print(f"FINAL TOTAL: ${total:.2f}")

if __name__ == "__main__":
    main()
