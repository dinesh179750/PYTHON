#Leap year program:
'''year=int(input("enter the year:"))
if (year%4==0 and year%100!=0)or(year%400==0):
    print(f"{year} is leap year")
else:
    print(f"{year} is not leap year")'''
#largest number between two num
'''a,b=4,5
if a>b:
    print(f"{a} is greater than {b}")
else:
    print(f"{b} is greater than {a}")'''
#prime number
'''import math

n = 5
prime = True

if n > 1:
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            prime = False
            break
else:
    prime = False

if prime:
    print(f"{n} is prime")
else:
    print(f"{n} is not prime")'''

#composite number
'''n=6
composite=True
if n>1:
    for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
            composite=False
            break
else:
    composite=False
if composite:
    print("not composite")
else:
    print("composite")'''

#happy number
'''n=19
s=set()
while n!=1 and n not  in s:
    s.add(n)
    n=sum(int(digit)**2 for digit in str(n))
if n==1:
    print("happy number")
else:
    print("not happy")'''

# largest number between three number
'''a,b,c=1,2,3
if a>b and a>c:
    print("a is greater")
elif b>a and b>c:
    print("b is greater")
else:
    print("c is greater")'''
# check wheather give alphabet is character or not
'''n='s'
if ord(n) in range(65,91):
    print("alphabet")
elif ord(n) in range (90,123):
    print(" alphabet")
else:
    print("not alphabet")'''
#check wheather given number is number or not
'''n='7'
if 'A'<=n<='Z' or 'a'<=n<='z':
    print("alphabets")
else:
    print("not alphabets")'''
#
'''n=10
if 0<=n<=9:
    print("num")
else:
    print("not num")'''
# check wheather specia; char or not
'''n='a'
if ('A'<=n<='Z'or 'a'<=n<='z' or 0<=n<=9):
    print("is not special char")
else:
    print("special char")'''
# check wheather the given number is char or number or special charcter.
'''n='@'
if ('A'<=n<='Z'or 'a'<=n<='z'):
    print("is alpha char")
elif '0'<=n<='9':
    print("num")
else:
    print("special char")'''

# fizzbuzz program that num div by 3 or 5 and (3,5)
'''n=10
if n%5==0 and n%3==0:
    print("fizzbuzz")
elif n%3==0:
    print("buzz")
elif n%5==0:
    print("fizz")
else:
    print("not valid input")'''
# Marks of students:
'''n=40
if n in range (85,100):
    print("A grade")
elif n in range (70,85):
    print("B grade")
elif n in range(60,70):
    print("C grade")
elif n in range(50,60):
    print("d grade")
else:
    print("fail")'''

# if nested loops:

# login in authentication
'''user_name='dinesh'
pass_word='dinesh@123'
u=input("enter the username:")
if u==user_name:
    p=input("enter the password:")
    
    if p==pass_word:
        print("login sucessful")
    else:
        print("not correct credentials")
else:
    print("invalid username")'''


#STUDENTS HAVE TO SCORE IN MORE THAN 35 IN EACH SUBJECT AND TOTAL MORE THAN 150
'''A=40
B=35
C=35
D=45
total=A+B+C+D
if A>=35 and B>=35 and C>=35 and D>=35:
    if total>=150:
        print("pass")
        print(f"{total}")
    else:
        print("fail")
else:
    print("fail")'''

#or
'''A=40
B=35
C=35
D=45
if A>35:
    if B>35:
        if C>35:
            if D>35:
                if A+B+C+D>150:
                    print("pass")
                else:
                    print("fail")
            else:
                print("fail in d")
        else:
                print("fail in c")
    else:
                print("fail in b")
else:
                print("fail in a")'''

                       # or
'''a=80
b=70
c=35
d=35
total=a+b+c+d
mark=True
if a<35:
       print("failed in a")
       mark=False
if b<35:
       print("failed in b")
       mark=False
if c<35:
       print("failed in c")
       mark=False
if d<35:
       print("failed in d")
       mark=False
if total<150:
       print("failed in total")
if mark==True:
       print("pass")
else:
       print("fail")'''

#ATM MONEY WITHDRAW
'''pin=0000
bal=10000
withdraw=2000
if int(input("enter the pin:"))==pin:
       if bal>0 and withdraw<bal:
           result=bal-withdraw
           print(f"{withdraw} amount is debit")
           print(f"{result} is balance")
       else:
        ("Invalid amount or check the balance")
else:
    print("invalid pin")'''
    
       #loops
# while loop:
# write a helloworld program upto n times:


'''mes=1
while mes<=5:
       print("hello! world")
       mes+=1'''


# print 1 to 10 numbers
'''
num=1
while num<=10:
       print(num)
       num+=1'''
# sum of n numbers:
'''n=10
i=1
s=0
while i<=n:
    s+=i
    i+=1
print("sum of first:",n, "total is",s)'''

#factorial
'''n=5
i=1
fact=1
while i<=n:
    fact=fact*i
    i+=1
print(fact)'''

#sum of number:
'''n=1234
s=0
while n>0:
    num=n%10
    s+=num
    n=n//10
print(s)'''

#print n even numbers ;
'''n=40
i=1
while i<=n:
    if i%2==0:
        i=i+1
    print(sum)'''
    
# print int in list 
'''l=['apple',3,45,[5,6],'mango',3.44]
i=0
while i<=len(l):
    if type(l[i])==int:
        print(l[i])
    i+=1'''

# print all even index values
'''a=['apple',3,45,[5,6],'mango',3.44,45,98]
i=0
l=[]
while i<len(a):
    if i%2==0:
        l=l+[a[i]]
    i=1+i
print(l)'''
    
# To segregate the string to seperate the number,alphabets and special charcters:
'''a='angygy567578^@@#'
i=0
num=''
alpha=''
spl=''
while (i<len(a)):
    if 'a'<a[i]<='z' or 'A'<a[i]<='Z':
        alpha=alpha+a[i]
    elif '0'<a[i]<'9':
        num=num+a[i]
    else:
        spl=spl+a[i]
    i=i+1
print("the numbers in string:",num)
print("the aplhabets in string:",alpha)
print("the special characters in string:",spl)'''

#odd numbers in the list:
'''l=[1,2,3,4,5,67,89]
Sum=0
i=0
while (i<len(l)):
    if l[i]%2!=0:
        Sum+=l[i]
    i+=1
print(Sum)'''

#sum of digits in number
'''i=23456
sum=0
while i>0:
    rem=i%10
    sum=sum+rem
    i=i//10
print(sum)'''

#reverse number:
'''n=1234
rev=0
while n>0:
    rem=n%10 
    rev=(rev*10)+rem
    n=n//10
print(rev)'''

#check Armstrong number 
'''n=1634
m=n
sum=0
p=len(str(n))
while n>0:
    rem=n%10
    sum=sum+rem**p
    n=n//10
if m==sum:
    print("armstrong number")
else:
    print("not armstrong number")'''

#reverse the string:
'''n='dinesh'
i=len(n)-1
rev=''
while i>=0:
    rev=rev+n[i]
    i=i-1
print(rev)'''
  #or 
'''n='dinesh'
i=0
rev=''
while i<len(n):
    rev=n[i]+rev
    i=i+1
print(rev) '''
# factorial number
'''n=5
fact=1
i=1
while i<=n:
    fact=fact*i
    i=i+1
print(fact)'''

# strong number:
'''n=145
m=n
sum=0
while n>0:
    rem=n%10
    fact=1
    i=1
    while i<=rem:
        fact*=i
        i+=1
    sum=sum+fact
    n=n//10
if m==sum:
    print(f"{m} is a strong number")
else:
    print(f"{m} is a not strong number") ''' 
    
#palindrome number:
'''n="mam"
m=n
rev=n[::-1]
if m==rev:
    print("palindrome")
else:
    print("not palindrome")'''

#fibonacci series:
'''n=10
n1=0
n2=1
count=0
while count<=n:
    nth=n1+n2
    n1=n2
    n2=nth
    count=count+1
    if n1%2!=0:
        print(n1,end=" ")'''
        
#MULTIPLICATION TABLE ;
'''n=5
i=1
while i<=10:
    result=n*i
    print(f"{n} X {i} = {result}" )
    i+=1'''
    
#favorite number;
'''l = [0, 1, 2, 3, 5]
i = 0
while i < len(l):
    if l[i] == i:
        print(f"Favorite number found! Index {i} matches value {l[i]}")
    i += 1'''

#swap two numbers;
'''a=5
b=6
a,b=b,a
print(f"value of {a} and {b}")'''

#frequency of number in list using target number
'''l=[1,2,3,4,5,1,2,1]
target=2
i=0
count=0
while i<len(l):
    if l[i]==target:
        count+=1
    i+=1
print(f"frequency of {target} is {count}")'''

# check wheather the given number is prime or not
'''n=12
i=2
flag=True
while i<n:
    if n%i==0:
      flag=False
    i+=1
if flag==True:
    print("prime")
else:
    print("not prime")'''
    
#print prime numbers
'''n=10
i=2
while i<n:
    i+=1
    j=2
    flag=True
    while j<i:
        if i%j==0:
            flag=False
        j+=1
    if flag:
        print(i,"prime number")
i+=1'''
               
# perfect number
'''n=28
i=1
sum=0
while i<n:
    if n%i==0:
        sum+=i
    i+=1
if n==sum:
    print("perfect number")
else:
    print("not perfect")'''
    
# for loop:
 # write a program to print 1 to 50 numbers:
'''for i in range(1,51):
    print(i)'''
    
#write a program to name without range funtion:
'''n="dinesh"
for i in n:
    print(i)'''
#write a program to print name in 10 times:
'''n="dinesh"
for i in range(1,10):
    print(n)'''

#write a program to print even index value only:
'''n="dinesh"
i=0
for i in n:
    if i%2==0:
        print(n)'''
 # write a program to print all even numbers:
'''for i  in range (0,51,2):
     print(i)'''

#write a program to print all even values in list:
'''n=[10,3,4,5,6,7,8]
m=[]
for i in range(0,len(n)):
    if n[i]%2==0:
        m=m+[n[i]]
print(m)'''
    
# write a program to convert list to dictionary and add values:
'''n=["ant","elephant","camel"]
d={}
for i in n:
    d[i]=len(i)
print(d)
'''
# write a program to separatenumbers and char set char as key and num as val:
'''l=["dinesh6","hemanth8"]
d={}
for i in l: #herer i will point to first value dinesh6
    ch=""
    num=""
    for j in i:  # here j=d point to first ch of i[dinesh6]
        if'A'<=j<='z':
            ch=ch+j # store the charcter in ch
        elif '0'<=j<='9':
            num=num+j  #stores  the number in num
    d[ch]=num # herer we assign key and value which are stored in ch and num
print(d)'''

#write a program to sum the digits of number present in the list:
'''l=[36,94,108,53,174]
li=[]
for i in l:
    sum=0
    while i>0:
        rem=i%10
        sum=sum+rem
        i=i//10
    li=li+[sum]
print(li)'''

#check prime using for loop
'''n=4
flag=True
for i in range(2,n):
    if n%i==0:
        flag=False
if flag:
    print("prime")
else:
    print("not prime")'''
    
# write a program to print all prime number in range :
'''n=50
l=[]
for i in range(2,n):
    j=2  
    flag=True
    for j in range(2,i):
        if i%j==0:
            flag=False
        j+=1
    if flag:
        print(i)
        l=l+[i]
print(l)'''
            
#using break to check wheather string contain alpha or num;
'''s="dineshkancharla"
flag=False
for i in s:
    if "A"<=i<="z" or "a"<=i<="z":
        flag=True  
if flag==False:
     print("it only alpha")
else:
    print("it also contain numbers and splchar")'''
    
    
    
#print 1 to 10 except 4
'''for i in range(1,11):
    if i==4:
        continue
    print(i)'''
   
   
#funtions used:
#write a program to add two num using funtions:
'''def add(a,b):
    sum=a+b
    print(sum)
add(1,0) '''


#write a program to prime numbers:
'''def prime(n,flag,i):
    for i in range(2,n):
        if n%i==0:
            flag=False
    if flag:
        print("prime")
    else:
        print("not prime")
        
prime(3,True,2)'''

#sum of n numbers:
'''def sum(n,i,sum):
    for i in range(1,n):
        sum=i+sum
    print(sum)
sum(10,1,0)'''

#range of prime numbers:
'''def prime_range(n):
    for i in range(2,n):
        flag=True
        for j in range(2,i):
            if i%j==0:
                flag=False
                break
        if flag:
            print(i,"prime")
prime_range(50)'''

#separate it contain special charcter and numbers and string:
'''def separete(string):
    a=[]
    s=[]
    n=[]
    for i in string:
        if 'A'<=i<='Z' or 'a'<=i<='z':
            a=a+[i]
        elif '0'<=i<='9':
            n=n+[i]
        else:
            s=s+[i]
    print(a)
    print(n)
    print(s)
separete('dinesh123@&5kancharla')'''

#i have list want to check all prime or not if prime print in list:
'''def check_prime(l):
    m=[]
    for i in l:
        flag=True
        if i<2:
            flag=False
        else:
            for j in range(2,i):
                if i%j==0:
                    flag=False
                    break
        if flag:
            m=m+[i]
    print(m)
check_prime([2,3,4,5,6,7,88])'''

#fibonacci series:
'''def fibonacci(n1,n2,n):
    count=0
    while count<n:
        nth=n1+n2
        n1=n2
        n2=nth
        count+=1
    if n1%2!=0:
        print(n1,end=" ")
        
fibonacci(0,1,10)'''
# series of fibonacci series:
'''def fibonacci(n1,n2,n):
    count=0
    while count<n:
        print(n1,end="")
        nth=n1+n2
        n2=nth
        n1=n2
        count+=1
fibonacci(0,1,20) '''   
#funtions using return:
'''def sum(a,b):
    sum=a+b
    return sum
print(sum(10,10))'''

#funtion withot arg and return values
'''def sum():
    a=int(input("enter the number :"))
    b=int(input("ent10er the number :"))
    sum=a+b
    print(sum)
sum()'''
#funtion with out arg:
'''def sum():
    a=int(input("enter the number :"))
    b=int(input("enter the number :"))
    sum=a+b
    return sum
res=sum()
print(res)'''

#write a program to reverse the string using funtion:
'''def revese(s):
    m=""
    for i in s:
        m=i+m
    print(m)
revese("dinesh")'''
#  or 
'''
def rev(s):
    m=s[::-1]
    return m
print(rev("dinesh"))
'''
# check wheather the string is palindrome or not:
'''
def palindrome():
    s='mam'
    if s==s[::-1]:
        print("palindrome")
    else:
        print("not palindrome") 
palindrome()
'''

#calculator :
'''
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
while True:
    c=int(input("enter the number 1-add,2-sub,3-mul,4-div,5-Stop:"))
    if c==5:
        break
    if c>5 and c==0:
        print("inavlid)
        continue
    a=int(input("enter the number:"))
    b=int(input("enter the number:"))
    if c==1:
        print(f"sum of{a},{b} is:",add(a,b))
    elif c==2:
        print(f"sub of{a},{b} is:",sub(a,b))
    elif c==3:
        print(f"mul of{a},{b} is:",mul(a,b))
    elif c==4:
        print(f"div of{a},{b} is:",div(a,b))
    else:
        print("invalid input")
'''
#nested function:
'''
def sum(a,b):
    sum=a+b
    def dinesh(c,d):
        vikas=c+d
    print(dinesh(1,2))
    print(sum)
sum(1,2)'''

# using return in nested function:
'''def sum(a,b):
    sum=a+b
    def dinesh(c,d):
        vikas=c+d
        return vikas
    print(dinesh(1,2))
    print(sum)
sum(1,2)'''

#using return function to every function :
'''def sum(a,b):
    sum=a+b
    def dinesh(c,d):
        sum=c+d
        return sum
    print(dinesh(1,2))
    return sum
print(sum(1,2))'''

'''def func(a,b):
    sum=a+b
    def dinesh(c,d):
        sum=c+d
        def he(e,f):
            sum=e+f
            return sum
        print(he(1,2))
        return sum
    print(dinesh(1,2))
    return sum
print(func(1,2))'''


#argument : positional argument:
'''def func(a,b):
    print(a)
    for i in b:
        print(b)
print(func("hell0",10))  #here i can iterable of integers
print(func(10,"hell0")) '''

#
'''def sum(a,b,c=0):
    sum=a+b+c
    print(sum)
sum(12,3,4)'''

#producto 5 number min of 2 non default values and max of 3 defaoult values;
'''def pro(a,b,c=1,d=1,e=1):
    product=a*b*c*d*e
    return product
print(pro(1,2,c=3,d=4,e=5))'''


# patterns :
 
# right triangle:
'''n=5
for i in range(n+1):
    print("*"*i)
print()'''
    
# pyramid :
'''
n=5
for i in range(n+1):
    print(" " *(n-i),end="")# here tells that number of space 
    print("*"*(2*i-1))# here 2*i-1 (gives odd number)
    '''
#left triangle:
'''n = 5
for i in range(1, n+1):
    print(" " * (n - i), end="")
    print("*" * i)'''

#full pyramid:
'''n = 5
# Top half (pyramid)
for i in range(1,n+1):
    print(" " * (n - i), end="")
    print("*" * (2*i - 1))

# Bottom half (inverted pyramid)
for i in range(n-1, 0, -1):
    print(" " * (n - i), end="")
    print("*" * (2*i - 1))'''
    

#pyramid;
'''n=5
for i in range(1,n+1):
    print(" "*(n-i),end="")
    print("*"*(2*i-1))
for i in range(n-1,0,-1):
    print(" "*(n-i),end="")
    print("*"*(2*i-1))'''
    
    
#linear search:
'''l=[1,23,4,5,6,7,89,9]
target=9
for i in range(len(l)):
    if target==l[i]:
        break
print(f" the index of target is {i}")'''

#two sum problem:
'''l=[1,23,4,5,6,7,89,9]
sum=11
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]+l[j]==sum:
            print(f"the index of two numbers  is:{i},{j}")'''
            
#binary search:
'''l = [1,2,3,4,5,6,7,8,9,10]
target = 2
low = 0
high = len(l) - 1

while low <= high:
    mid = (low + high) // 2
    if l[mid] == target:
        print(f"index value: {mid}")
        break
    elif l[mid] < target:
        low = mid + 1
    else:
        high = mid - 1'''
        
 #diamound pattern       
        
'''n=5
for i in range(n):
    print(" "*(n-i),end="")
    print("*"*(2*i-1))
for i in range(n-1,0,-1):
    print(" "*(n-i),end="")
    print("*"*(2*i-1))'''


#using ** kwargs to store keyword arguments:
'''def sam(*a,**kwargs):
    # * refer to pack some values:
    print(a) # here it will store only positional args in form of tuple
    print(kwargs) # here it will store the data in form of dictionary and using **
sam(1,2,3,4,name="dinesh",age=22)'''

#
'''a={1:100,2:200,3:300}
print(a.items())


a={1:100,2:200,3:300}
for i,j in a.items():
    print(i,j)

def sap(**b):
    for key,value in b.items():
        print(key,":",value)
sap(name="dinesh",age=20)'''

# syntax:
#def function(positional,*a,default,**b)


#types of variables:
'''a=100  #global variable it have access to all the function
def func():
    b=90 # local variable can access to within the function and nested function
    print(a)
    print(b)
    def func1():
        c=60 # non local variable can access only within function if there is any nested funtion inside these function it can access
        print(a)
        print(b)
        print(c)
    func1()
    print(a)
    print(b)
func()
print(a)'''


# to modify global variable value :
'''a=100  #global variable it have access to all the function
def func():
    global a # to modify global variable  write global variable name:
    a=900
    b=90 # local variable can access to within the function and nested function
    print(a)
    print(b)
func ()
print(a)'''

# strong number using functions:
'''def fact(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
def strong(n):
    sum=0
    while n>0:
        rem=n%10
        sum=sum+fact(rem)
        n=n//10
    return sum
n=145
if n==strong(n):
    print(f"strong number:{n}")
else:
    print(f"not a strong number:{n}")'''
        
# print series of strong numbers:
'''def fact(n):
    fact=1
    for i  in range(1,n+1):
        fact=fact*i
    return fact
def check(n):
    sum=0
    while n>0:
        num=n%10
        sum=sum+fact(num)
        n//=10
    return sum
def strong(m,n):
    for i in range(m,n+1):
        if i==check(i):
            print(i)
strong(1,5000)'''

#armstrong number using two different funtions:
'''def check(n):
    sum=0
    p=len(str(n))
    while n>0:
        num=n%10
        sum=sum+num**p
        n=n//10
    return sum
def series(m,n):
    for i in range(m,n+1):
        if i==check(i):
            print(i)
series(1,1000)'''

#prime number series;
'''def prime(n):
    flag=True
    while n>=2:
        for i in range(2,n):
            if n%i==0:
                flag=False
        return flag
def series(m,n):
    for i in range(m,n+1):
        if prime(i):
            print(i)
series(1,100)'''
    
# two sum problem:
'''def sum(nums,target):
    num1=0
    num2=0
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j]==target:
                print(i,j)
sum([2,7,11,15],26)'''

#BUBBLE SORT:
'''def sort(l):
    n=len(l)
    for i in range(n-1):
        for j in range(n-i-1):
            if l[j]>l[j+1]:
                l[j],l[j+1]=l[j+1],l[j]
                print(l)           
sort([9,8,7,6,5,4])'''

#selection sort:
'''def insert(l):
    n=len(l)
    for i in range(n):
        index=i
        for j in range(i+1,n):
            if l[j]<l[i]:
                l[j],l[i]=l[i],l[j]
                print(l)
insert([64, 25, 12, 22, 11])'''

#highest digit in a number:
'''def high(n):
    high=0
    while n>0:
        rem=n%10
        n//=10
        if rem>high:
            high=rem
    print(high)
high(475)'''

#lowest digit in number:
'''def high(n):
    low=9
    while n>0:
        rem=n%10
        n//=10
        if rem<low:
            low=rem
    print(low)
high(47519)'''

#selection:
'''def sel(l):
    n=len(l)
    for i in range(0,n+1):
        for j in range(i+1,n):
            if l[j]<l[i]:
                l[i],l[j]=l[j],l[i]
                print(l)
                
sel([2,1,7,89,1])'''

'''def sel(l):
    n=len(l)
    for i in range(n-1):
        min_index=i
        for j in range(i+1,n):
            if l[j]<l[min_index]:
                min_index=j
        if  min_index!=i:
            l[i],l[ min_index]=l[ min_index],l[i]
            print(l)
                
sel([5,2,1,3,9,7])'''

#
'''def sort(a,b):
    c=a+b
    n=len(c)
    for i in range(n-1):
        for j in range(n-i-1):
            if c[j]>c[j+1]:
                c[j],c[j+1]=c[j+1],c[j]
                print(c)
print(sort(a=[1,3,5,7],b=[2,4,6,7]))'''


# 
'''def merge(a,b):
    c=[]
    i=0
    j=0
    while i<len(a) and j<len(b):
        if a[i]<b[j]:
            c.append(a[i])
            i=i+1
        elif a[i]>b[j]:
            c.append(b[j])
            j+=1
        elif a[i]==b[i]:
            c.append(a[i])
            i+=1
            j+=1
    c=c+a[i:]+b[j:]
    return c
print(merge(a=[1,3,5,7,8,89],b=[2,4,5,7]))'''


#
'''def sort(a,b):
    c=[]
    i=0
    j=0
    while i<len(a)  and j<len(b):
        if a[i]<b[j]:
            c.append(a[i])
            i+=1
        else:
            c.append(b[j])
    return c
print(sort(a=[1,3,5,7,9],b=[2,4,6,8]))'''

#
'''l=[1,2,3,4,5,1,3,5]
i=0
while i < len(l):
    for j in range(i+1,len(l)):'''
    
#sum of two number:
'''l=[2,6,7,10,16,17,19]
target=24
i=0
while i<len(l):
    for j in range(i+1,len(l)):
        if l[i]+l[j]==target:
            print(l[i],"+",l[j],"=",target)
    i+=1
    '''
    
    #
'''def sum(l,t):
    i=0
    while i<len(l):
        for j in range(i+1,len(l)):
            if l[i]+l[j]==t:
                print(l[i],"+",l[j],"=",t)
        i+=1
sum(l=[2,6,7,10,16,17,19],t=24) '''

'''l=[2,6,7,10,16,17,19]
i=0
j=len(l)-1
while i<j:
    if l[i]+l[j]==24:
        print(l[i],l[j])
        i+=1
        j-=1
    elif l[i]+l[j]>24:
        j-=1
    else:
        i+=1'''
        
'''l=[1,2,3,4,5,1,2,3,45]
i=0
while i<len(l):
    count=0
    for j in range(0,len(l)):
        if l[j]==l[i]:
            count+=1
    print(l[i] ,count)
    i+=1'''

#
'''a="python is easy"
b=[]
word=a.split()
i=len(word)-1
while i>=0:
    b.append(word[i])
    i-=1
print(b)'''

# Remove Duplicates from Sorted Array
'''l=[1,1,1,2,3,4,4]
i=0
while i<len(l)-1:
    if l[i]==l[i+1]:
        l.pop(i+1)
    else:
        i=i+1
print(l)'''

#Search Insert Position
'''l=[1,3,5,6]
t=5
i=0
while i<len(l)-1:
    if l[i]==t:
        print(i)
        break
    else:
        i+=1'''
        
#Length of Last Word
'''s = "Hello World"
b=s.split()
i=len(b)-1
while i==len(b)-1:
    print(len(b[i]))
    break'''


#Plus One
'''l = [1,2,9]
i=len(l)-1
while i>=0:
    if l[i]<9:
        l[i]+=1
        break
    else:
        l[i]=0
    i-=1
print(l)'''

#Sqrt(x)
'''import math
x=5
b=math.sqrt(x)
print(b)'''

#
'''
    '''
    
#max and min in unsorted array 
'''l = [2, 4, 56, 8, 1, 1]
maximum = l[0]
minimum = l[0]

i = 1
while i < len(l):
    if l[i] > maximum:
        maximum = l[i]
    elif l[i] < minimum:
        minimum = l[i]
    i += 1

print("Max:", maximum)
print("Min:", minimum)'''


#sum of diagnal :
'''a=[[1,2,3],
[4,5,6],
[7,8,9]]
sum=0
s_sum=0
for i in range(len(a)):
    sum=sum+a[i][i]
for j in range(len(a)):
  s_sum=s_sum+a[j][(len(a)-1-j)]
print(s_sum)
print(sum)'''
# move  all zero to the end of list:
'''l = [1, 2, 0, 3, 4, 0, 5]
n = len(l)
i = 0
j = 0

while i < n:
    if l[i] != 0:
        l[j], l[i] = l[i], l[j]
        j += 1
    i += 1 

print(l)'''

'''n=5
if n&1==0:
    print("even")
else:
    print("odd")'''
        
            
#recursive functioins:
'''def fact(n):
    if n==0 or n==1:
        return 1
    return n*fact(n-1)
print(fact(5))'''

#max number in array  
