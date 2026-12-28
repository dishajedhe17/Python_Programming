from functools import reduce

Multiplication = lambda No1, No2: No1 * No2

def main():
    Data = []

    print("Enter number of elements : ")
    Size = int(input())

    print("Enter the numbers : ")

    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    RData = reduce(Multiplication, Data)

    print("Product of all elements : ", RData)

if __name__ == "__main__":
    main()