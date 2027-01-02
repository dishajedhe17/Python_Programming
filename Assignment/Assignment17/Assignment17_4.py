def SumFactors(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    return Sum

def main():
    print("Enter number:")
    Value = int(input())

    Result = SumFactors(Value)

    print("Addition of factors:", Result)

if __name__ == "__main__":
    main()