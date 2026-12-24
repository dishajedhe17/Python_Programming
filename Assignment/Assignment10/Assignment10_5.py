def DisplayOdd(No):
    for i in range(1, No + 1, 2):
        print(i, end=" ")

def main():
    print("Enter number: ")
    Value = int(input())

    DisplayOdd(Value)

if __name__ == "__main__":
    main()