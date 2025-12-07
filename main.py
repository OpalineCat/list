elist = []
print()

numbers = [1, 2, 3, 4, 5]
print(numbers)

triples = [1, 2, 3] * 3
print(triples)

alist = [100, 200, 300, 400, 500]
alist = alist[3:1:-1]
print(alist, "\n")

alist.append(23)
print(alist)

alist.remove(400)
print(alist)

alist.insert(2,23456789)
print(alist)

print("first value" , alist[0])
print("last value" , alist[-1])

nlist = [200 , 200 , 12, 12 , 23456789 , 23456789]
print(nlist.count(12))

print(max(nlist))
print(min(nlist))


