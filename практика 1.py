import math
def z1(x,y):
    return (math.cos(x))**4+(math.sin(y))**2+0.25*(math.sin(2*x))**2-1

def z2(x,y):
    return (math.sin(y+x))*(math.sin(y-x))
print(round(z1(10,20),3),round(z2(20,30),3))
