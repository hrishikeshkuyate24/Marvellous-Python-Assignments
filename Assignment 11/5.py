# Palindrome check for Number

def ChekPallindrome(No):
    givenNum = No
    reverseNum = 0

    while No > 0:
        rem = No % 10
        reverseNum = reverseNum * 10 + rem
        No = No // 10

    if(givenNum == reverseNum):
        return True
    else:
        return False


def main():
    Num = int(input("Enter the Number : ")) 

    Ans = ChekPallindrome(Num)

    if Ans :
        print("Given Number is Pallindrome")
    else :
        print("Given Number is NOT palindrome")


if __name__ == "__main__":
    main()