def main():
    print("Enter marks : ")
    iMarks = int(input())

    if(iMarks >= 75):
        print("Distinction")

    elif(iMarks >= 60):
        print("First Class")

    elif(iMarks >= 50):
        print("Second Class")

    else:
        print("Fail")

if __name__ == "__main__":
    main()