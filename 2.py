import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
equ='x**3 - x - 11'
def f(x):
    try:
        #hello
        
        return eval(equ)
    except Exception as e:
        print(f"Invalid synatx due to {e}")
        exit(1)
def df(x):
    return 3*x**2-1
    
x0=float(input("Enter guess : "))
if df(x0)==0:
    print("Division  by zero")
    exit(1)

N=100
e=1e-10
itr=1
table=[]
while itr<=N:
    x1=x0-f(x0)/df(x0)
    error=abs(x1-x0)
    table.append([itr,x0,x1,f(x0),df(x0)])
    if error<e:
        break
    elif f(x1)==0:
        break
    else:
        x0=x1
    itr=itr+1
if itr>N:
    print("NOT in itr")
else:
    T=pd.DataFrame(table,columns=["itr","x0","x1","f(x0)","df(f,x0)"])
    print(T.to_string(index=False))
    x=np.linspace(x0-15,x0+15,1000)
    plt.plot(x,f(x))
    plt.show()

