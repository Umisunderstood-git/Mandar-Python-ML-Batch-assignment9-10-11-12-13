#write a program that checks the factors

def main():
    ans=getFactors(16)
    print(ans)

def getFactors(number):
    list=[]
    for i in range(1,number+1):
        if number%i==0:
            list.append(i)
    return list

if __name__=="__main__":
    main()