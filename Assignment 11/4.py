#Program to reverse a given number 
def ReverseNumber(No):

    ReverseNo = 0
    while No > 0:
        num = No % 10
        ReverseNo = ReverseNo * 10 + num
        No = No // 10
    return ReverseNo


def main():
    No = int(input("enter your number :"))

    Ans = ReverseNumber(No)
    print("Result is :", Ans)


if __name__ == "__main__":
    main()