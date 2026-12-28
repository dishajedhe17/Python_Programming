Max = lambda No1,No2 :  No1 if No1 > No2 else No2

def main():
    print("Enter first number : ")
    No1 = int(input())

    print("Enter second number : ")
    No2 = int(input())

    Ret = Max(No1, No2)

    print("Maximum is :",Ret )

if __name__ == "__main__":
    main()