#list , Tuple,  Dictionary, Set
""" SET """
# mutable, no duplicate, unordered,  semi - hetrogeneous
# s = {1,2,3,4,5,"hello",(1,2,3)} 

# for i in s:
#   print(i)

# print(hash("Vishal"))


""" set method """
# s = {1,2,3,4}
# s.add(5)
# s.remove(3)
# s.discard(7)
# s.clear()
# print(s)

a = {1,2,3,4}
b = {3,4,5,6}

# c = a.union(b)
# print(c)
# c = b.intersection(a)
# print(c)

# a.difference(b)
# b.difference(a)

# print(a)
# print(b)

# a.symmetric_difference(b)
# b.symmetric_difference(a)
# print(a)
# print(b)

""" union = a | b
    intersection = a & b
    difference = a - b
    symmetric difference = a ^ b
 """


""" DICtionary -> mutable , duplicate , ordered, hetrogeneous"""

#key : value pair
# d = {1:"HELLO"}
# print(d)
# d.update({1:200})
# print(d)

# if key already present h to update hoga , otherwise create ho jaiga


# d = {1:10,2:20,3:30,4:40}

# for i in d:
#   print(f"the key is {i} and it's value is : {d[i]}")

# #directly getting the values 
# for i in d.values():
#   print(i)

# help(dict)


d1 = {10:100,20:200,30:300}
d2 = {40:400,50:500,60:600}

for i in d2:
  # d1.update({i:d2[i]})
  d1[i] = d2[i]

print(d1)