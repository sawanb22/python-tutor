def main():
    bill = float(input("Bill: "))
    people = int(input("People: "))
    if people <= 0:
        print("Enter at least one person.")
    else:
        print(f"Each person pays: {bill / people:.2f}")


if __name__ == "__main__":
    main()
