# A for loop is used to repeat a block of code a specific number of times.
# It is useful when you know in advance how many times you want to do something.
# Syntax:
# for variable in range(some_number):
#   do something
# 'variable' changes each time through the loop


#end r1
name = ('luka')
age = 16

for i in range(age):
    print(name)

for i in range(1,11):
    print(i)
#end r2




    num = int(input("Enter a number: "))

if num % 2 == 0:
    print("num is even")
else:
    print("num is odd")
#end r3


for i in range(1, 21):
    if i % 2 == 0:
     print(i ,"is even")
    else:
     print(i ,"is odd")
