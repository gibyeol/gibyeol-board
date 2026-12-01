import sys,re
t=re.sub(r'\s+',' ',open(sys.argv[1]).read())
w=int(sys.argv[3]) if len(sys.argv)>3 else 250
for m in re.finditer(sys.argv[2],t,re.I):
    print('>>',t[max(0,m.start()-w):m.end()+w]);print()
