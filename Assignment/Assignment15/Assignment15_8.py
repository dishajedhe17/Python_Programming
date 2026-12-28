CheckDivisible = lambda No: No % 3 == 0 and No % 5 == 0

def main():
    Data = []

    print("Enter number of elements : ")
    Size = int(input())

    print("Enter the numbers : ")

    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    FData = list(filter(CheckDivisible, Data))

    print("Numbers divisible by both 3 and 5 : ", FData)


if __name__ == "__main__":
    main()