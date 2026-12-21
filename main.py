import re,glob
z=re.findall
for w in glob.glob('/input/*'):open(f'/out{w[3:-2]}out','w').write('%s'%sum(map(int,z(r'took=(\d+)ms',open(w).read()))))