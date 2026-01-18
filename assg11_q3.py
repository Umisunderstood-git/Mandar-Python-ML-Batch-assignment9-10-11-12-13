#write a program that accepts input and gives the sum of digits

#use a modulo operator on a integer

def main():
    ans=getDigSum(561)
    print(ans)

def getDigSum(num):
    sum=0
    i=0
    for i in range(num):
        sum=sum+num%10 
        num=num//10   
        if num==0:
            break
    return sum

if __name__=="__main__":
    main()