n = int(input("Enter a no.: "))
rev = 0
num = n

while n > 0:
    rev = rev * 10 + n % 10
    n = n // 10

if rev == num:
    print("Palindrome")
else:
    print("not a Palindrome") 