from functools import reduce

Sum = lambda No1, No2 : No1 + No2

def main():
    Data = []

    print("Enter number of elements : ")
    Size = int(input())

    print("Enter the numbers : ")

    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    RData = reduce(Sum, Data)
    print("Addition of elements : ",RData)
    
if __name__ == "__main__":
    main()
