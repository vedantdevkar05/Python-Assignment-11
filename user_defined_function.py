def ReverseNumber(no):
    rev = 0
    digit = 0

    while(no > 0):
        digit = no % 10
        rev = (rev * 10) + digit
        no = no // 10

    return rev

def main():
    value = int(input("Enter number : "))

    ans = ReverseNumber(value)
    print(ans)

if __name__ == "__main__":
    main()
