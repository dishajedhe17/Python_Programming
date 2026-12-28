Multiplication = lambda No1, No2 : No1 * No2 
    
def main():
    print("Enter first number : ")
    No1 = int(input())

    print("Enter second number : ")
    No2 = int(input())

    Ret = Multiplication(No1,No2)
    print("Multiplication is :",Ret)

if __name__ == "__main__":
    main()