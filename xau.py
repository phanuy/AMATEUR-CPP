s='Da   Lattt  Thanh Pho  hoa'
while '  ' in s:
    s=s.replace('  ',' ')
for i in s:
    if i*2:
        s=s.replace(i*2,i*1)
print(s)
