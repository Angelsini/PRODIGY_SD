def celsius(C):
     C=C[:-1]
     C=int(C)
     F=(9/5)*C+32
     K=C+273.15
     return (f"{F} F , {K} K")
def fahrenhiet(F):
    F=F[:-1]
    F=int(F)
    C=(5/9)*(F-32)
    K=(32-F)*(5/9)+273.15                   
    return (f"{C} C , {K} K")
def kelvin(K):
    K=K[:-1]
    K=int(K)
    C=K-273
    F=(9/5)*(290.939-K)
    return (f"{C} C , {F} F")
a=input("Enter the temperature in unit:")
if a[-1]=='C':
    print(celsius(a))
elif a[-1]=='F':
    print(fahrenhiet(a))
elif a[-1]=='K':
    print(kelvin(a))
else:
    print("Invalid Temperature!")