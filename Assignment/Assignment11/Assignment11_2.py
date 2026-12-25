def main():
    print("Enter number : ")
    iNo = int(input())

    iCnt = 0

    while(iNo > 0):
        iNo = iNo / 10
        iCnt = iCnt + 1

    print("Number of digits are :", iCnt)

if __name__ == "__main__":
    main()