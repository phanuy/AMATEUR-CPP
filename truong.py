s=str(input())
vt=0
t=0
for i in range(len(s)):
    if s[i]=='?':
        vt=i+1
    else:
       t+=(i+1)*int(s[i]) 
n=int(s[9])
d=0
for i in range(10):
    d=t+(vt*i)
    if d%11==0:
        print(i)
        break
