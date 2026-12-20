import re,glob
p,=glob.glob('/input/*')
print(sum(map(int,re.findall('took=(\d+)ms',open(p).read()))),file=open(p.replace('in','out'),'w'))