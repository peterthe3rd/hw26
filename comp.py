def main():
    try:
        num = int(input("Enter a positive integer: "))
        if num <= 0:
            raise ValueError
    except Exception:
        print("Invalid input")
        return

    odds = [i for i in range(1, num) if i % 2 != 0]
    evens = [i for i in range(num) if i % 2 == 0]

    print("Odds under", num, ":", odds)
    print("Evens under", num, ":", evens)

    fruits = ['apple', 'banana', 'mango', 'orange', 'grape']
    updated = [i.capitalize() for i in fruits]
    print("Original:", fruits)
    print("Updated:", updated)

if __name__ == "__main__":
    main()