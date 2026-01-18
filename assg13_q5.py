#Write a program that accepts marks and prints grade

def main():
    getGrade(99)

def getGrade(num):
    if num>=75:
        print("Dinstinction")
    elif num>=65 and num<75:
        print("First Class")
    elif num>=50 and num<65:
        print("Second class")
    else:
        print("Fail")
    
if __name__=="__main__":
    main()