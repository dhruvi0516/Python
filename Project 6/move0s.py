def move_zeros_to_end(numbers):
    non_zero_elements = [num for num in numbers if num != 0]
    zero_count = len(numbers) - len(non_zero_elements)
    numbers[:] = non_zero_elements + [0] * zero_count
nums = [0, 1, 0, 3, 12]
move_zeros_to_end(nums)
print(nums)

def move0(a):
    i = 0
    c = len(a)
    while(i<c):
        if(a[i] == 0):
            a.append(0)
            del a[i]
            c -= 1
            i -= 1
        i += 1
b = [0,0,1,0,3,12]
move0(b)
print(b)