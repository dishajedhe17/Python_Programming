def ChkGreater(No1, No2):
    if (No1 > No2):
        print("Greater Number is : ",No1)
    elif No2 > No1:
        print("Greater Number is :",No2)
    else:
        print("Both numbers are equal")

def main():
    print("Enter first number : ")
    No1 = int(input())
    print("Enter second number : ")
    No2 = int(input())

    ChkGreater(No1,No2)

if __name__ == "__main__":
    main()