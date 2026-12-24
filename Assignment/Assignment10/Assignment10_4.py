def DisplayEven(No):
    for i in range(2, No + 1, 2):
        print(i, end=" ")

def main():
    print("Enter number: ")
    Value = int(input())

    DisplayEven(Value)

if __name__ == "__main__":
    main()