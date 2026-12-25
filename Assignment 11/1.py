#Program to check whether the given number is prime or not


def CheckPrime(No):

    count = 0

    for i in range(1, No + 1,1):
        if No % i == 0:
            count = count + 1

    return count


def main():
    print("Enter your Number : ")
    No = int(input())
    print("Your Number is : ", No)

    Ans = CheckPrime(No)

    if(Ans >  2):
        print("Your Number is not Prime")
    else:   
        print("Your Number is Prime")


if __name__ == "__main__":
    main()