def main():
    print("Enter number : ")
    iNo = int(input())

    iRev = 0

    while iNo > 0:
        iDigit = iNo % 10
        iRev = (iRev * 10) + iDigit
        iNo = int(iNo / 10)

    print("Reverse number :", iRev)

if __name__ == "__main__":
    main()