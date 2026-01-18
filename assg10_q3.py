#Write a program that accepts one number and returns factorial of that number

def main():
    ans=getFactorial(5)
    print(ans)

def getFactorial(number):
    mul=1
    for i in range(number,0,-1):
        mul=mul*i
    return mul


if __name__=="__main__":
    main()