def main():
    print("Enter first number : ")
    iNo1 = int(input())

    print("Enter second number : ")
    iNo2 = int(input())

    iAns = iNo1 + iNo2
    print("Addition is :", iAns)

    iAns = iNo1 - iNo2
    print("Subtraction is :", iAns)

    iAns = iNo1 * iNo2
    print("Multiplication is :", iAns)

    if(iNo2 != 0):
        iAns = iNo1 / iNo2
        print("Division is :", iAns)
    else:
        print("Division is not possible")

if __name__ == "__main__":
    main()