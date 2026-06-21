""" Exception Handling """

# error like indentation and syntax can not be handled

# 1: ZeroDivisionError

# a = int(input("Enter the number: "))

# try:
#   print(10/a)
# except Exception as e:
#   print(e)
# else:
#   print("Will run only if excpet don't")
# finally:
#   print("Will run no matter what")

# print("Reached")


a = int(input("Enter your age :- "))

try:
  if a < 10 or a > 18:
    raise ValueError("Age Restricted")
  else:
    print("Welcome")
except Exception as e:
  print(e)