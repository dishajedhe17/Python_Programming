def Chknum(No):
    if(No % 5 == 0):
        return True
    else:
        return False

def main():
    print("Enter the number : ")
    value = int (input())

    Result = Chknum(value)

    print(Result)
    
if __name__ == "__main__":
    main()    