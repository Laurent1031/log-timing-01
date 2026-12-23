import glob,re
e,=glob.glob("/input/*")
open(f"/out{e[3:-2]}out","w").write(str(sum(map(int,re.findall("took=(\d{1,30})ms",open(e).read())))))