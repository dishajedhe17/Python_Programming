def main():
    print("Enter number : ")
    iNo = int(input())

    iSum = 0

    while iNo > 0:
        iDigit = iNo % 10
        iSum = iSum + iDigit
        iNo = int(iNo / 10)

    print("Sum of digits :", iSum)

if __name__ == "__main__":
    main()