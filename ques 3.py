Num=int(input("enter the number"))
sum=0

for i in range(1,Num,1):
    if Num%i==0:
        print(i)
        sum=sum+i

print(sum)  
if sum==Num:
    print("it is a perfect number")
else:
    print("it is not a perfect number")    