def Display(No):
    for i in range(No):
        print("*", end=" ")

def main():
    value = print("Enter the number : ")
    value = int(input())

    Display(value)
    
if __name__ == "__main__":
    main()    