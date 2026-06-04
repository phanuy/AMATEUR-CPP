fi=open('CAU2.inp')
s=fi.readline()
fi.close()
n=len(s)
fo=open('CAU2.out','w')
for i in range(1,n+1,2):
    if s[i-1]=='A':
        print('Z',file=fo)
    else:
        print(chr(ord(s[i-1])-int(s[i])),end='',file=fo)
fo.close()
