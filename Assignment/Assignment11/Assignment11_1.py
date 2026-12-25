def main():
    print("Enter number : ")
    iNo = int(input())

    iCnt = 0

    for i in range(1, iNo + 1):
        if(iNo % i == 0):
            iCnt = iCnt + 1

    if(iCnt == 2):
        print("Prime Number")
    else:
        print("Not a Prime Number")

if __name__ == "__main__":
    main()
