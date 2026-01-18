#Check if the number is a perfect number


def main():
    ans=chkPer(8128)
    print(ans)

def chkPer(num):
    list=[]
    sum=0
    for i in range(1,num):
        if num%i==0:
            list.append(i)
    for i in range(len(list)):
        sum=sum+list[i]
    if sum==num:
        return f"{num} is a Perfect number"
    else:
        return f"{num} is not a perfect number"
    
if __name__=="__main__":
    main()