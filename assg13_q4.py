#Get binary equivalent of a decimal
#returning the decimal equivalent in a list

def main():
    ans=getbin(10)
    print(ans)


def getbin(num):
    list=[]
    finList=[]
    r=0
    for r in range(0,100):
        rem=num%2 #0 1
        num=num//2 
        list.append(rem) #[0,1]
        if num==0:
            break
    for i in range(len(list)-1,-1,-1):
        finList.append(list[i])
    
    return finList
    



if __name__=="__main__":
    main()
    



