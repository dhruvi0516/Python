sign='+'
pi=0
counter=0
den=1

for i in range(100000):
    
    if sign =='+':
        pi+=4/den 
        sign='-'
    else:
        pi-= 4/den
        sign ='+'
    counter+=1
    den+=2

    if int(pi*100)==314:

        print(counter)
        print(pi)
        break