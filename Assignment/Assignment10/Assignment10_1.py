def Table(No):
    for i in range(1, 11):
        print(No * i, end=" ")

def main():
    print("Enter number: ")
    Value = int(input())

    Table(Value)

if __name__ == "__main__":
    main()
