CheckDivisible = lambda No : No % 5 == 0
    
def main():
    print("Enter number : ")
    No = int(input())

    Ret = CheckDivisible(No)
    print(Ret)

if __name__ == "__main__":
    main()