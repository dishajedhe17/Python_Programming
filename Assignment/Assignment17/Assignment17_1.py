import Arithmetic

def main():
    print("Enter first number:")
    No1 = int(input())

    print("Enter second number:")
    No2 = int(input())

    print("Addition:", Arithmetic.Add(No1, No2))
    print("Subtraction:", Arithmetic.Sub(No1, No2))
    print("Multiplication:", Arithmetic.Mult(No1, No2))

    if No2 != 0:
        print("Division:", Arithmetic.Div(No1, No2))
    else:
        print("Division not possible")

if __name__ == "__main__":
    main()
