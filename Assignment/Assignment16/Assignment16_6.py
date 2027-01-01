def Chknum(No):
    if No > 0:
        print("Positive Number")
    elif No < 0:
        print("Negative Number")
    else:
        print("Zero")

def main():
    print("Enter the number : ")
    value = int (input())

    Result = Chknum(value)
    
if __name__ == "__main__":
    main()    