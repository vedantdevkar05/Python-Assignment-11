def CountDigits(no):
    count = 0

    if(no == 0):
        return 1

    while(no > 0):
        count = count + 1
        no = no // 10

    return count

def main():
    value = int(input("Enter number : "))

    ans = CountDigits(value)
    print(ans)

if __name__ == "__main__":
    main()
