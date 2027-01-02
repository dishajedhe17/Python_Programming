def Display(No):
    for i in range(No):
        for j in range(No - i):
            print("*", end=" ")

        print()

def main():
    print("Enter number:")
    Value = int(input())

    Display(Value)

if __name__ == "__main__":
    main()