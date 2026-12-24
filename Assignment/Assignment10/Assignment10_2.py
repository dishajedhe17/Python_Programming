def SumNatural(No):
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + i

    return Sum

def main():
    print("Enter number: ")
    Value = int(input())

    Ret = SumNatural(Value)

    print("Sum is:", Ret)

if __name__ == "__main__":
    main()