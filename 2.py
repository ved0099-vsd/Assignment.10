def Sum(no):
    total = 0
    for i in range(1, no + 1):
        total = total + i
    print(total)

def main():
    Sum(5)

if __name__ == "__main__":
    main()