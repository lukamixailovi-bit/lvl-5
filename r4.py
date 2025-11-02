for n in range(1, 21):
    if n % 2 == 0:
     print(f"{n} is even")
    else:
     print(f"{n} is odd")

#and operator:True only if both values are True
print(True and True)    # True
print(True and False)   # False
print(False and True)   # False
print(False and False)  # False
#or operator:True if at least one value is True
print(True or True)     # True
print(True or False)    # True
print(False or True)    # True
print(False or False)   # False
#Combined operators:and has higher priority than OR
print(True and False or False or True)
#True and False = False
#False or False = False
#False or True = True
#Final result = True
