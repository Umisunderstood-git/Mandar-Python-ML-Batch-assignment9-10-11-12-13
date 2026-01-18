#write a program that intakes a number and returns count of digits in that number

#we are using a floor division operator 
def main():
    ans=getDigits(10111)
    print(ans)

def getDigits(number):
    if number==0:
        return 1
    num=number
    counter=1
    for counter in range(1,num):
        num=num//10
        if num==0:
            break
        

    return counter 




if __name__=="__main__":
    main()