def second_largest(numbers):
    first = second = None

    for num in numbers:
        if first is None or num > first:
            second = first
            first = num
        elif num != first and (second is None or num > second):
            second = num
    return second
input_list = [1,2,3,4,5,6]
result = second_largest(input_list)
print(result) 

def secondlarge(a):
    b = sorted(a)
    return b[len(b)-2]
print(secondlarge([1,2,3,4,5,6]))