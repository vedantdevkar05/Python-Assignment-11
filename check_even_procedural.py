def ChkPalindrome(no):
    temp = no
    rev = 0
    digit = 0

    while(no > 0):
        digit = no % 10
        rev = (rev * 10) + digit
        no = no // 10

    if(temp == rev):
        return True
    else:
        return False

def main():
    value = int(input("Enter number : "))

    result = ChkPalindrome(value)

    if(result == True):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()
