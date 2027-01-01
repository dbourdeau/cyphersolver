"""Simple systems tried on the unexplained word NDM (Gottheil 1906) in the AH 901 tashqil."""
A='אבגדהוזחטיכלמנסעפצקרשת'
V=[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]
w='נדם'.translate(str.maketrans('ךםןףץ','כמנפצ')); n=[A.index(c) for c in w]
print('atbash',''.join(A[21-i] for i in n)); print('albam',''.join(A[(i+11)%22] for i in n)); print('reversed',w[::-1])
print('value',sum(V[i] for i in n),'shifts',[''.join(A[(i+k)%22] for i in n) for k in range(1,22)])
