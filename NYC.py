#check whether it is a leap year or not
""" leap year is the year which is divisible by 4
while century year is the year which is divisible by 400"""
# year = int(input("Enter the year: "))
# if year % 4 == 0:
#     if year % 400 == 0:
#          print(f"{year} is a leap year as well as century year.")        
#     else:
#         print(f"{year} is a century year.")      
# elif year % 400 == 0:
#     print(f"{year} is a century year.")    
# else:
#     print(f"{year} is not a leap year")    

# n = int(input("Enter no: "))
# for i in range(n,n-n,-1):
#     print(i)

# a = "A"
# print(ord(a))

#TABLE OF 5 USING RANGE()

# for i in range(5,51,5):
#     print(i)

# TABLE OF USER INPUT

# t = int(input("Enter the table you want: "))

# for i in range(t,t*10+1,t):
#     print(i)

# TABLE FORMAT

# t = int(input("Enter the table you want:- "))
# for i in range(1,11,1):
#     print(f"{t} X {i} = {t*i}")

#FACTORIAL

# n = int(input("Enter the no:- "))
# fact = 1
# for i in range(1,n+1):
#     fact = fact*i
# print(fact)    

#PERFECT NO:

# a = int(input("enter a no: "))
# s = 0
# for i in range(1,a):
#     if a % i == 0:
#         s += i

# if s == a:
#     print("perfect no")
# else:
#     print("not a perfect no.")    

#PRIME NO.

# n = int(input("Enter a no.:- "))
# count = 0
# for i in range(1,n+1):
#     if n % i == 0:
#         count = count + 1 

# if count == 2:
#     print("prime no.")
# else:
#     print('not a prime no. but "It is a composite no."')    


#REVERSE PRITING SEPARATELY (for specific no, when the no. is known)

# n = 456
##### n = str(n)   // without using string
#    for i in n:
#       print(i)
# n = 456
# print(n % 10)   # 6
# n = n // 10     # n=45
# print(n % 10)   # 5
# n = n // 10     # n=4
# print(n % 10)   # 4

#REVERSE PRITING SEPARATELY

# n = int(input("Enter a no:- "))
# while n > 0:
#     print(n % 10)
#     n = n // 10

#REVERSE PRITING SEQUENTIALLY

# n = int(input("Enter a no.: "))
# rev = 0
# num = n

# while n > 0:
#     rev = rev * 10 + n % 10
#     n = n // 10
    
# print(f"{rev} is the reverse of {num}")

#PALINDROME

# n = int(input("Enter a no.: "))
# rev = 0
# num = n

# while n > 0:
#     rev = rev * 10 + n % 10
#     n = n // 10

# if rev == num:
#     print("Palindrome")
# else:
#     print("not a Palindrome")        

# NUMBER_GAME

# import random
# computer = random.randint(1,100)
# tries = 0

# while True:
#     tries = tries + 1
#     human = int(input("Guess a no. between 1-100 :- "))
#     if human == computer:
#         print(f"Congratulations you guessed the correct no. in {tries} tries!")
#         break
#     elif human > computer:
#         print("sorry wrong guess, go lower!")
#     elif human < computer:
#         print("sorry wrong guess, go higher!")        

# import random
# choices = ["Rock", "paper", "Scissors"]
# com = random.choice(choices)
# print(" Rock: 1\n","Paper: 2\n","scissorss: 3")
# user = int(input("select your preferred no:  "))

# if com