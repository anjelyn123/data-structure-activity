def display_menu():
    print("\nBitwise Operations Menu:")
    print("1. AND (&)")
    print("2. OR (|)")
    print("3. XOR (^)")
    print("4. NOT (~) [only for first number]")
    print("5. Left Shift (<<)")
    print("6. Right Shift (>>)")
    print("0. Exit")

def get_binary_str(n):
    return bin(n)[2:].zfill(8)

def main():
    while True:
        display_menu()
        choice = input("Select an operation (0-6): ")

        if choice == '0':
            print("Exiting program.")
            break

        if choice in ['1', '2', '3', '5', '6']:
            a = int(input("Enter first integer: "))
            b = int(input("Enter second integer: "))
        elif choice == '4':
            a = int(input("Enter an integer: "))
        else:
            print("Invalid selection.")
            continue

        print("\nResult:")
        if choice == '1':
            result = a & b
            op = '&'
        elif choice == '2':
            result = a | b
            op = '|'
        elif choice == '3':
            result = a ^ b
            op = '^'
        elif choice == '4':
            result = ~a
            op = '~'
            print(f"{op}{a} = {result}")
            print(f"{op}{get_binary_str(a)} = {get_binary_str(result & 0xFF)}")
            continue
        elif choice == '5':
            result = a << b
            op = '<<'
        elif choice == '6':
            result = a >> b
            op = '>>'
        else:
            print("Unknown error.")
            continue

        print(f"{a} ({get_binary_str(a)}) {op} {b} ({get_binary_str(b)}) = {result} ({get_binary_str(result)})")

if __name__ == "__main__":
    main()
