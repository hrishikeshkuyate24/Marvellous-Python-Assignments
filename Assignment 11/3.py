#Program to calculate the sum of digits in a given number

def SumOfDigits(No):
    Sum = 0
    NoStr = str(No)

    # for i in range(len(NoStr)+ 1):       # 1 way
    #     rem = No % 10
    #     Sum = Sum + rem
    #     No = No // 10
    # return Sum

    for i in NoStr:                       # 2 way
        Sum = Sum + int(i)


    return Sum

def main():
    No = int(input("enter your Number : "))

    Ans = SumOfDigits(No)
    print("Sum of digits in the given number is : ", Ans)

if __name__ == "__main__":
    main()