#Write a program that accepts one number and prints all the even number until that


def main():
    getEven(5)

def getEven(number):
    for i in range(number+1):
        if i %2==0:
            print(i)

if __name__=="__main__":
    main()