# f6208_im188 (M en 17, figures written 01-28): does not fit the 38-number disk. Solved from the cipher alone, by eye, 2 Jan 2027.
# first words: "03 13 19 06 20 [doce] 20 06 18 19 08 06 15 01 16 06" = antes doce septiembre
import re
K={3:'a',1:'b',4:'c',2:'d',6:'e',5:'f',7:'g',8:'i',11:'j',14:'l',15:'m',13:'n',12:'n',25:'o',28:'o',18:'p',16:'r',20:'s',19:'t',24:'u',21:'z'}
t=open('set3/copy1_civil2.txt').read().split('@f6208_im188')[1].split('\n',1)[1]
print(re.sub(r'\[[^\]]*\]|\d+|[ /\n]',lambda m:m.group() if m.group()[0]=='[' else '' if not m.group().strip() or m.group()=='/' else K.get(int(m.group()),'<'+m.group()+'>'),t))
