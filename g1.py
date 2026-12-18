l = [10,45,43,67,85,45,32]

largest = l[0]

for i in range(len(l)):
    if l[i]>largest:
        largest=l[i]

print(largest)