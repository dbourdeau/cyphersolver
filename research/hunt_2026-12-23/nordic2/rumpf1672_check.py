"""3.01.18 inv. 208 scan 26 right (Rumpf, Paris, 25 Nov 1672): the frozen rule of targets/wijngaerden1673."""
A="abcdefghiklmnopqrstuwxyz"; C=[82,43,67,31,47,73,88,81,90,34,84]
f=lambda ind:"".join(A[(ind-1+(n-28)//3)%24] for n in C)
for i in range(1,25): print(i,f(i),"<- indicator written (12.)" if i==12 else "")
