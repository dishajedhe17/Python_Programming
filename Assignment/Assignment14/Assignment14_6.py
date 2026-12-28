CheckOdd = lambda No : No % 2 != 0
    
def main():
    print("Enter number : ")
    No = int(input())

    Ret = CheckOdd(No)
    print(Ret)
if __name__ == "__main__":
    main()

    