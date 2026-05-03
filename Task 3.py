'''
1)
n=int(input("Enter your no:"))
count=0
if n<0:
    print("not a positive no")
else:
    for i in range(1,n+1):
        count+=i
print(count)

2)
n = int(input("Enter a num:"))
rev = 0
t = n
while t>0:
    d = t%10
    rev = rev*10+d
    t//=10
if n==rev:
    print("Palindrome")
else:
    print ("Not a Palindrome")
    
3)
n = int(input("Enter a num:"))
for i in range (1,11,1):
    print(n , "*",i,"=",i*n)

4)
n = int(input("Enter a num:"))
c = 0
while n>0:
    n//=10
    c+=1
print(c)

        
5)
n=int(input("Enter your no:"))
product=1
for i in range(1,n+1):
    product*=i
print(product)

6)
n=int(input("Enter your no:"))
count=0
if n<0:
    print("not a prime no")
else:
    for i in range(1,n+1):
        if n%i==0:
            count+=1
        if count>2:
            break
    if count==2:
        print("prime no")
    else:
        print("not a prime no")

7)
word = input("Enter a word:")
rev = word[::-1]
if word == rev:
     print("Palindrome")
else:
    print ("Not a Palindrome")
    
       
        
    
        
        
        
        
    







            
            


































    
