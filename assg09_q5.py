#Write a program that accepts one number and checks whether its divisble by 5 and 



def main():
    checkw5n3(30)

def checkw5n3(num):
    for i in range(3,6,1):
        if num%i==0:
            print(f"{num} is divisble by {i}")
   
if __name__=="__main__":
    main()