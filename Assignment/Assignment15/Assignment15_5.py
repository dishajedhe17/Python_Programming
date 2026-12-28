from functools import reduce

Maximum = lambda No1, No2 : No1 if No1 > No2 else No2

def main():
    Data = []

    print("Enter number of elements : ")
    Size = int(input())

    print("Enter the numbers : ")

    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    RData = reduce(Maximum, Data)
    print("Maximum element is : ",RData)
    
if __name__ == "__main__":
    main()
