def CountDigits(No):
    Count = 0

    if No == 0:
        return 1

    while No != 0:
        No = No // 10
        Count = Count + 1

    return Count

def main():
    print("Enter number:")
    Value = int(input())

    Result = CountDigits(Value)

    print("Number of digits:", Result)

if __name__ == "__main__":
    main()