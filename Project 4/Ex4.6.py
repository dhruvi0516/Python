'''def average(n,*args):
    return (n+sum(args))/(len(args))
print(average(20,30,40,50,60,70,80,90,100))
print(average(20,30))
print(average(20))'''
def pattern(n):
    for i in range(1, n+1):
        print(" " * (n-i) + "* " * i)
pattern(9)