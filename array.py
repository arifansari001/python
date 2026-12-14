# num = [100,500,900,800,600,400]
# mine = []
# for x in reversed(num) :
#     mine.append(x)
# print(mine)

# array = [1,2,3,4,5,6]
#
# i = 0
# j = len(array) - 1
# print(i)
# print(j)
# print(array[i])
# print(array[j])
# while i < j:
#     array[i],array[j] = array[j],array[i]
#     i += 1
#     j -= 1
# print(array)
#
# print(array[::-1])


# for numbers in range(1,101):
#     fizzBuzz_game = ""
#     if numbers % 3 == 0 :
#        fizzBuzz_game = "Fizz"
#     if numbers % 5 == 0 :
#        fizzBuzz_game = "Buzz"
#     if numbers % 3 == 0 and numbers % 5 == 0 :
#       fizzBuzz_game = "FizzBuzz"
#
# print(fizzBuzz_game)
# for numbers in range(1,101):
#    if numbers % 3 == 0 :
#          print( "Fizz")
#    elif numbers % 5 == 0 :
#          print( "Buzz")
#    elif numbers % 3 == 0 and numbers % 5 == 0 :
#          print( "fizzBuzz")
#    else:
#        print(numbers)

import random
word_list = ["sand","water","books"]
random_word = random.choice(word_list) #step 1
print(random_word)

placeholder = ""              #step 2
word_len = len(random_word)
for each_letter in range(word_len):    # range(len(random_word))
    placeholder += "_"
print(placeholder)

display = ""

while display != random_word:
    user_guess = input("Guess a letter: ").lower()

for letter in random_word:
    if letter == user_guess:
        display += letter
    else:
        display += "_"
print(display)





# for letter in random_word:
#     if letter == user_guess:
#         print("Right")
#     else:
#         print("Wrong")

