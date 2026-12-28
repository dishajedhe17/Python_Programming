Min = lambda No1,No2 :  No1 if No1 < No2 else No2

def main():
    print("Enter first number : ")
    No1 = int(input())

    print("Enter second number : ")
    No2 = int(input())

    Ret = Min(No1, No2)

    print("Minimum is :",Ret )

if __name__ == "__main__":
    main()