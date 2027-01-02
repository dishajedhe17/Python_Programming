def Minimum(BList):
    Min = BList[0]

    for i in BList:
        if i < Min:
            Min = i

    return Min

def main():
    Data = []

    print("Enter number of elements:")
    Size = int(input())

    print("Enter elements:")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Result = Minimum(Data)

    print("Minimum number is:", Result)

if __name__ == "__main__":
    main()