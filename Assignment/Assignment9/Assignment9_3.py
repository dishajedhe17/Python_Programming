def Square(No):
    Ans = No * No
    return Ans

def main():
    print("Enter number: ")
    Value = int(input())

    Ret = Square(Value)

    print("Square is:", Ret)

if __name__ == "__main__":
    main()