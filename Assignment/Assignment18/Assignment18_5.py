import MarvellousNum

def ListPrime(BList):
    Sum = 0

    for i in BList:
        if MarvellousNum.ChkPrime(i):
            Sum = Sum + i

    return Sum

def main():
    Data = []

    print("Enter number of elements:")
    Size = int(input())

    print("Enter elements:")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Result = ListPrime(Data)

    print("Addition of prime numbers is:", Result)

if __name__ == "__main__":
    main()