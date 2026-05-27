#1+2+3+4+5=15
startnum=int(input("Enter a starting number:"))
endnum=int(input("Enter a ending number: "))
sum=0
for i in range(startnum,endnum+1):
    sum=sum+i
print(f"The sum of numbers between {startnum} and {endnum} is {sum}.")