Square = lambda No: No * No

def main():
    Data = []

    print("Enter number of elements : ")
    Size = int(input())

    print("Enter the numbers : ")

    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    MData = list(map(Square, Data))
    print("Squares of number : ",MData)
    
if __name__ == "__main__":
    main()
