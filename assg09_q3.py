#Write a program that accepts one number and prints the square of that number

def main():
    num=int(input("Enter number: "))
    ans=getSquare(num)
    print(f"Square of {num} is {ans}")


def getSquare(number):
    return number**2

if __name__=="__main__":
    main()

