def DisplayLength(Name):
    return len(Name)

def main():
    print("Enter name:")
    Value = input()

    Result = DisplayLength(Value)

    print("Length is:", Result)

if __name__ == "__main__":
    main()