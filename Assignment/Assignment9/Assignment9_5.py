def ChkDivisible(No):
    if (No % 3 == 0) and (No % 5 == 0):
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")

def main():
    print("Enter number: ")
    Value = int(input())

    ChkDivisible(Value)

if __name__ == "__main__":
    main()