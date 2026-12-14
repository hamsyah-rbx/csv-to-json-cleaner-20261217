import glob,json,re
f=glob.glob("/input/*")[0]
s=open(f,newline="").read()
R,r=[],[]
for m in re.finditer(r'(?:[ \t]*"([^"]*(?:""[^"]*)*)"[ \t]*|([^,\r\n]*))(,|\r?\n|$)',s):
 if m.start()==len(s)and not r:break
 q,u,p=m.groups()
 r.append((u.strip()if u else q and q.replace('""','"'))or None)
 if p!=",":
  if any(r):R.append(r)
  r=[]
json.dump([dict(zip(R[0],r+[None]*len(R[0])))for r in R[1:]],open("/output/"+f[7:-2]+"out","w"))