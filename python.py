import math
def columb_law(Q,q,r,k=9*10**9):
    Q=float(input("value of Q"))
    q=float(input("value of q"))
    r=float(input("value of r"))
    F=(k*Q*q)/(r**2)
    print(F)
    return(F)
columb_law(20,10,1.5)
