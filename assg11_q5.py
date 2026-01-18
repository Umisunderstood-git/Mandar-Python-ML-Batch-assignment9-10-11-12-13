#Write a program that accepts a number and prints reverse of that number

def main():
    ans=getrev(141)    
    print(ans)

def getrev(number):
    ognumber=number
    var=0
    for i in range(number):
    
        num1=number%10     #3.  2          1
        var=var*10+num1   #3.  30+2=32.  320+1=321
        number=number//10 #12. 1
        if number==0:
            break
    if ognumber==var:
        return var, "Palindrome"
    else:
        return var, "not a palindrome"

if __name__=="__main__":
    main()

