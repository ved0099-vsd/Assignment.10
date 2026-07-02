def Factorial(no):
    factorial = 1
    for i in range(1, no + 1):
        factorial = factorial * i
    print(factorial)

def main():
    Factorial(5)

if __name__ == "__main__":
    main()