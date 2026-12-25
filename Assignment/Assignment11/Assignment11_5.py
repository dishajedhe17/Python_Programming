def main():
    print("Enter number : ")
    iNo = int(input())

    iTemp = iNo
    iRev = 0

    while iNo > 0:
        iDigit = iNo % 10
        iRev = (iRev * 10) + iDigit
        iNo = int(iNo / 10)

    if iTemp == iRev:
        print("Number is Palindrome")
    else:
        print("Number is Not Palindrome")

if __name__ == "__main__":
    main()