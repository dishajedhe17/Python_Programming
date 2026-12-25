def main():
    print("Enter number : ")
    iNo = int(input())

    iSum = 0

    for i in range(1, iNo):
        if(iNo % i == 0):
            iSum = iSum + i

    if(iSum == iNo):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()