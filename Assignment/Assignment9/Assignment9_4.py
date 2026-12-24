def Cube(No):
    Ans = No * No * No
    return Ans

def main():
    print("Enter number: ")
    Value = int(input())

    Ret = Cube(Value)

    print("Cube is:", Ret)

if __name__ == "__main__":
    main()