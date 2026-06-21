#IF - ELSE

# money = int(input("Enter the amount: "))

# if money < 10:
#   print("ICE CREAM DONE")
# elif money < 20:
#   print("NO ICE CREAM")
# else:
#   print("HELLO")


# a = int(input("Enter the number: "))
# b = int(input("Enter the number: "))

# if a > b:
#   print(a)
# else:
#   print(b)

# LEAP YEAR CODE
a = int(input("Enter the number: "))

if a % 100 == 0 and a % 400 == 0:
  print("ITs a leap year")
elif a % 100 != 0 and a % 4 == 0:
  print("ITs a leap year")
else:
  print("No leap year")
