def main():
    while True:
        print("\n---------------------------------------------------------")
        print("   PYTHON FUNCTION ARGUMENTS LABORATORY ACTIVITY")
        print("1. Part 1: Basic Function Arguments")
        print("2. Part 2: Positional vs Keyword Arguments")
        print("3. Part 3: Default Arguments")
        print("4. Part 4: Create Your Own Function (Drinks)")
        print("5. Part 5: Mini Challenge (Calculator)")
        print("0. Exit")
        print("---------------------------------------------------------")

        choice = input("Enter your choice (0-5): ")

        if choice == '1':
            run_part_1()
        elif choice == '2':
            run_part_2()
        elif choice == '3':
            run_part_3()
        elif choice == '4':
            run_part_4()
        elif choice == '5':
            run_part_5()
        elif choice == '0':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 0 and 5.")
        
        input("\nPress Enter to continue...")


# Part 1 — Basic Function Arguments
def run_part_1():
    print("\n--- PART 1: Basic Function Arguments ---")
    
    def describe_pet(animal_type, pet_name):
        print(f"I have a {animal_type} and its name is {pet_name}.")

    print("Calling function 3 times:")
    describe_pet("hamster", "Fuzzy")
    describe_pet("goldfish", "Bubbles")
    describe_pet("parrot", "Squawk")


# Part 2 — Positional vs Keyword Arguments
def run_part_2():
    print("\n--- PART 2: Positional vs Keyword Arguments ---")
    
    # Re-defining the function for Part 2 context
    def describe_pet(animal_type, pet_name):
        print(f"I have a {animal_type} and its name is {pet_name}.")

    print("1. Using positional arguments:")
    describe_pet("dog", "Sunshine")

    print("2. Using keyword arguments (reversed order):")
    describe_pet(pet_name="Luna", animal_type="cat")


# Part 3 — Default Arguments
def run_part_3():
    print("\n--- PART 3: Default Arguments ---")
    

    def describe_pet(pet_name, animal_type="dog"):
        print(f"I have a {animal_type} and its name is {pet_name}.")

    print("1. Calling describe_pet('Brownie') - uses default:")
    describe_pet("Brownie")

    print("2. Calling describe_pet('Nugget', 'chicken') - overrides default:")
    describe_pet("Nugget", "chicken")


# Part 4 — Create Your Own Function
def run_part_4():
    print("\n--- PART 4: Create Your Own Function (Order Drink) ---")
    
    def order_drink(drink, size="medium", iced=False):
        if iced:
            temp = "iced"
        else:
            temp = "hot"
        
        return f"Your order: {size} {temp} {drink}"

    print("1. Order a default drink:")
    print(order_drink("coffee"))

    print("2. Order a large hot chocolate (no ice):")
    print(order_drink("chocolate", size="small"))

    print("3. Order a small iced matcha milk tea (iced = True):")
    print(order_drink("matcha milk tea", "large", iced=True))

# Part 5 — Mini Challenge (Calculator)
def run_part_5():
    print("\n--- PART 5: Mini Challenge (Calculator) ---")
    
    def compute(operation, num1, num2=1):
        if operation == "add":
            return num1 + num2
        elif operation == "multiply":
            return num1 * num2
        elif operation == "subtract":
            return num1 - num2
        else:
            return "Invalid operation"

    print('1. compute("add", 5, 10):')
    result1 = compute("add", 5, 10)
    print(f"   Result: {result1}")

    print('2. compute("multiply", num1=3, num2=4):')
    result2 = compute("multiply", num1=3, num2=4)
    print(f"   Result: {result2}")

    print('3. compute("subtract", 20) (uses default num2=1):')
    result3 = compute("subtract", 20)
    print(f"   Result: {result3}")

    print('4. Try an invalid operation:')
    result4 = compute("divide", 10, 2)
    print(f"   Result: {result4}")

# ---------------------------------------------------------
# ENTRY POINT
# ---------------------------------------------------------
if __name__ == "__main__":
    main()