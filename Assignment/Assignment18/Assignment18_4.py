def Frequency(BList, No):
    Count = 0

    for i in BList:
        if i == No:
            Count = Count + 1

    return Count

def main():
    Data = []

    print("Enter number of elements:")
    Size = int(input())

    print("Enter elements:")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Enter element to search:")
    Value = int(input())

    Result = Frequency(Data, Value)

    print("Frequency is:", Result)

if __name__ == "__main__":
    main()