def Maximum(BList):
    Max = BList[0]

    for i in BList:
        if i > Max:
            Max = i

    return Max

def main():
    Data = []

    print("Enter number of elements:")
    Size = int(input())

    print("Enter elements:")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Result = Maximum(Data)

    print("Maximum number is:", Result)

if __name__ == "__main__":
    main()