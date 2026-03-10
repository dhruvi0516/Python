'''def is_ordered(sequence):
    return list(sequence) == sorted(sequence)

print(is_ordered([1, 2, 3]))
print(is_ordered([2, 3, 1]))
'''
def is_ordered(a):
    i = 0
    while(i<len(a)-1):
        if(a[i]>a[i+1]):
            return False
        i=i+1
    return True
print(is_ordered([1, 2, 3]))
print(is_ordered([2, 3, 1]))