import glob,re
f,=glob.glob('/input/*')
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(f).read()))),file=open('/output/'+f[7:-2]+'out','w'))