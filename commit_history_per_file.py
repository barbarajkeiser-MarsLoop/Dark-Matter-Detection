# Per-file commit counts with exact-rename following (git log --name-status -M100%).
# Run inside a directory that holds clones of numpy/ and scipy/. Counts a commit as a bug fix if its subject starts with "BUG:".
import subprocess,sys,json,collections
def history(repo):
    out=subprocess.run(['git','-C',repo,'log','--name-status','-M100%','--format=%x01%H\t%s'],capture_output=True,text=True,errors='replace').stdout
    alias={}  # old path -> current path (valid going back in time)
    tot=collections.Counter(); bug=collections.Counter(); tot_nofollow=collections.Counter()
    commits=out.split('\x01')[1:]
    for c in commits:   # newest first
        lines=c.split('\n'); h,_,subj=lines[0].partition('\t')
        isbug=subj.startswith('BUG:') or subj.startswith('BUG ') 
        touched=set()
        for l in lines[1:]:
            if not l.strip() or '\t' not in l: continue
            parts=l.split('\t'); st=parts[0]
            if st.startswith('R'):
                old,new=parts[1],parts[2]
                cur=alias.get(new,new); touched.add(cur); alias[old]=cur
                tot_nofollow[new]+=1
            else:
                p=parts[1]; touched.add(alias.get(p,p)); tot_nofollow[p]+=1
        for f in touched:
            tot[f]+=1
            if isbug: bug[f]+=1
    return tot,bug,tot_nofollow,len(commits)
res={}
for r in ('numpy','scipy'):
    t,b,n,nc=history(r); res[r]={'tot':t,'bug':b,'tot_nf':n,'ncommits':nc}
    print(r,nc,'commits; files seen',len(t),'bug commits total',sum(1 for _ in b))
import pickle; pickle.dump(res,open('hist.pkl','wb'))
