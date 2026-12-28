CountEven = lambda No: No % 2 == 0

def main():
    Data = []

    print("Enter number of elements : ")
    Size = int(input())

    print("Enter the numbers : ")

    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    FData = list(filter(CountEven, Data))

    RData = len(FData)
    print("Count of even numbers : ", RData)


if __name__ == "__main__":
    main()