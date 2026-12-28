Greater = lambda No: len(No) > 5

def main():
    print("Enter number of strings:")
    Size = int(input())

    Data = []

    for i in range(Size):
        print("Enter string:")
        Value = input()
        Data.append(Value)

    FData = list(filter(Greater, Data))

    print("Strings having length greater than 5:", FData)

if __name__ == "__main__":
    main()