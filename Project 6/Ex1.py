def swap(lst):
    for i in range(0, len(lst) - 1, 2):
        lst[i], lst[i + 1] = lst[i + 1], lst[i]
    return lst

l1 = [1, 2, 3, 4, 5]
l2 = swap(l1)
print(l2)

def swap(a):
    for i in range(len(a)):
        if (i % 2 == 1):
            t = a[i]
            a[i] = a[i-1]
            a[i-1] = t
    return a
print(swap([1,2,3,4,5]))