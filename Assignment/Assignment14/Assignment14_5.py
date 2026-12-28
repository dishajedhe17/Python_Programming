CheckEven = lambda No : No % 2 == 0
    
def main():
    print("Enter number : ")
    No = int(input())

    Ret = CheckEven(No)
    print(Ret)

if __name__ == "__main__":
    main()