#Write a program that accepts one number and prints the square of that number

def main():
    num=int(input("Enter number: "))
    ans=getCube(num)
    print(f"Cube of {num} is {ans}")


def getCube(number):
    return number**3

if __name__=="__main__":
    main()

