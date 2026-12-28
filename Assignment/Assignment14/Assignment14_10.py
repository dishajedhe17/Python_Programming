CheckLarge = lambda No1, No2, No3 : No1 if No1 > No2 and No1 > No3 else (No2 if No2 > No3 else No3)  
    
def main():
    print("Enter first number : ")
    No1 = int(input())

    print("Enter second number : ")
    No2 = int(input())

    print("Enter third number : ")
    No3 = int(input())

    Ret = CheckLarge(No1,No2,No3)
    print("Largest number is is :",Ret)

if __name__ == "__main__":
    main()