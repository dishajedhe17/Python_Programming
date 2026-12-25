def main():
    print("Enter number : ")
    iNo = int(input())

    iBinary = ""

    if iNo == 0:
        iBinary = "0"

    while iNo > 0:
        iDigit = iNo % 2
        iBinary = str(iDigit) + iBinary
        iNo = int(iNo / 2)

    print("Binary equivalent :", iBinary)

if __name__ == "__main__":
    main()