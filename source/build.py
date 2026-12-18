# unused, ignore

import re,os,json,shutil,zipfile,html as H
R=os.path.dirname(os.path.abspath(__file__));O=os.path.abspath(os.path.join(R,'..'));BASE=os.environ.get('GAUG_BASE','/')
VERS=[{'id':'v1','tag':'Latest'}]
LATEST=VERS[0]['id']
# Page sources (all auto-discovered, no lists to maintain):
#   source/start.html              overview fragment feeding Home and the version Overview page
#   source/pages/NN-slug.html      pages shared by every version; NN- prefix sets nav order
#   source/general/slug.html       pages outside the versions (Home is always first)
#   source/content/<ver>/slug.html overrides a shared page for that version, or adds a
#                                  version-only page (index.html overrides the Overview)
KEEP={'source','.git','__pycache__'}
for n in os.listdir(O):
    p=os.path.join(O,n)
    if os.path.isdir(p) and n not in KEEP: shutil.rmtree(p,ignore_errors=True)
for n in ['index.html','404.html','search.json','style.css','site.js','partials.js']:
    try: os.remove(os.path.join(O,n))
    except OSError: pass
src=open(R+'/start.html',encoding='utf-8').read()
st=re.search(r'<section id="start"[^>]*>(.*?)</section>',src,re.S).group(1).strip().replace('@V@',LATEST)
a=st.index('<h2>Quick start</h2>');b=st.index('<h2>Running programs</h2>')
head,qs,run=st[:a],st[a:b],st[b:]
def rd(p): return open(p,encoding='utf-8').read()
def title_of(b,fb):
    m=re.search(r'<h1[^>]*>(.*?)</h1>',b,re.S)
    return H.unescape(re.sub(r'<[^>]+>','',m.group(1))).strip() if m else fb
def frag(path,fb):
    b=rd(path).strip().replace('@V@',LATEST)
    return title_of(b,fb),b
def pages_in(d):
    out=[]
    if not os.path.isdir(d): return out
    for f in os.listdir(d):
        if f.endswith('.html'):
            m=re.match(r'(\d+)-',f)
            out.append(((int(m.group(1)) if m else 999),re.sub(r'^\d+-','',f)[:-5],f))
    return [(s,f) for _,s,f in sorted(out)]
shared=[]
for s,f in pages_in(R+'/pages'):
    if s in('','index','installation'): continue
    t,b=frag(os.path.join(R,'pages',f),s);shared.append((s,t,b))
vl=''.join('<a href="/%s/"><span>Gaug %s</span><span>%s</span></a>'%(v['id'],v['id'],v['tag']) for v in VERS)
home=head+qs+'<h2>Install</h2><p>Download Gaug from the <a href="/%s/installation/">installation page</a>.</p>'%LATEST+'<h2>Documentation versions</h2><div class="vl">'+vl+'</div><p>Language-wide topics such as <a href="/syntax/">syntax</a> live outside the versions. Everything else is documented per version.</p>'
general=[('','Home',home)]
for s,f in pages_in(R+'/general'):
    t,b=frag(os.path.join(R,'general',f),s);general.append((s,t,b))
import hashlib
PLAT=['Windows','Linux','macOS','Zip archive','Other']
def plat(n):
    l=n.lower()
    for k,p in (('win','Windows'),('linux','Linux'),('mac','macOS'),('darwin','macOS'),('osx','macOS')):
        if k in l: return p
    for e,p in (('.exe','Windows'),('.msi','Windows'),('.dmg','macOS'),('.pkg','macOS'),('.deb','Linux'),('.rpm','Linux'),('.appimage','Linux'),('.tar.gz','Linux'),('.tgz','Linux'),('.tar.xz','Linux'),('.sh','Linux'),('.zip','Zip archive'),('.7z','Zip archive')):
        if l.endswith(e): return p
    return 'Other'
def hs(n):
    for u in ('B','KB','MB','GB'):
        if n<1024 or u=='GB': return ('%d %s'%(n,u)) if u=='B' else '%.1f %s'%(n,u)
        n/=1024
def install_body(v):
    d=os.path.join(R,'downloads',v);mf=os.path.join(R,'downloads','installs.json')
    man=json.load(open(mf)).get(v,{}) if os.path.exists(mf) else {}
    files=sorted(f for f in os.listdir(d) if os.path.isfile(os.path.join(d,f)) and not f.startswith('.')) if os.path.isdir(d) else []
    b='<h1>Install Gaug %s</h1>'%v
    if not files: return b+'<p class="lead">Installers for Gaug %s are not available yet.</p>'%v
    os.makedirs(os.path.join(O,'downloads',v),exist_ok=True)
    g={}
    for f in files:
        p=os.path.join(d,f);shutil.copy(p,os.path.join(O,'downloads',v,f))
        h=hashlib.sha256()
        with open(p,'rb') as fh:
            for c in iter(lambda:fh.read(1<<20),b''):h.update(c)
        m=man.get(f,{});pl=m.get('platform') or plat(f)
        g.setdefault(pl,[]).append('<tr><td><a href="/downloads/%s/%s" download>%s</a>%s</td><td>%s</td><td>%s</td><td><code>%s</code></td></tr>'%(v,f,f,'<span class="nt">%s</span>'%m['note'] if m.get('note') else '',m.get('label',''),hs(os.path.getsize(p)),h.hexdigest()))
    b+='<p class="lead">Choose the download that matches your system.</p>'
    for pl in sorted(g,key=lambda x:(PLAT.index(x) if x in PLAT else 9,x)):
        b+='<h2>%s</h2><div class="tw dl"><table><tr><th>File</th><th>Details</th><th>Size</th><th>SHA-256</th></tr>%s</table></div>'%(pl,''.join(g[pl]))
    b+='<h2 class="pf">Verify a download</h2><p>Compare the SHA-256 value above with your file. Run <code>sha256sum FILE</code> on Linux, <code>shasum -a 256 FILE</code> on macOS, or <code>certutil -hashfile FILE SHA256</code> on Windows.</p>'
    b+='<h2 class="pf">Run your first script</h2><pre><code># main.gaug\nprint("Hello World!");</code></pre><pre><code>&gt; gaug.exe main.gaug\nHello World!</code></pre>'
    return b
def vpages(v):
    out=[('','Overview',None),('installation','Installation',install_body(v))]+shared
    cdir=os.path.join(R,'content',v)
    have={s for s,_,_ in out}|{'index'}
    for s,f in pages_in(cdir):
        if s not in have:
            t,b=frag(os.path.join(cdir,f),s);out.append((s,t,b));have.add(s)
    res=[];ovr=''
    for s,t,b in out:
        f=os.path.join(cdir,('index' if s=='' else s)+'.html')
        if os.path.exists(f): t,b=frag(f,t)
        if s=='': ovr=b
        res.append((s,t,b))
    topics=''.join('<li><a href="/%s/%s/">%s</a></li>'%(v,s,t) for s,t,_ in res if s)
    ov='<h1>Gaug %s</h1><p class="lead">Reference for Gaug %s. Pick a topic from the navigation.</p><ul>%s</ul>%s'%(v,v,topics,run)
    return [(s,t,(ovr or ov) if s=='' else b) for s,t,b in res]
VP={v['id']:vpages(v['id']) for v in VERS}
icon="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%238c8c90'/%3E%3Crect x='8' y='8' width='16' height='16' fill='%23b9b9bd'/%3E%3C/svg%3E"
logo='<svg viewBox="0 0 32 32" role="img" aria-label="Temporary Gaug icon"><title>Temporary icon, replaced when the Gaug icon is finished</title><rect width="32" height="32" fill="#8c8c90"/><rect x="8" y="8" width="16" height="16" fill="#b9b9bd"/><rect x="14" y="14" width="10" height="4" fill="#8c8c90"/></svg>'
def rel(h,cur):
    if cur=='/404/': pre=root=BASE
    else:
        pre=('../'*len([x for x in cur.split('/') if x])) or './';root=pre
    h=re.sub(r'(href|src)="/(?!/)',lambda m:'%s="%s'%(m.group(1),pre),h)
    return h.replace('<body','<body data-root="%s"'%root,1)
def page(title,body,cur,*a,**k): return rel(_page(title,body,cur,*a,**k),cur)
def _page(title,body,cur,ver=None,slg='',pn='',gen=False):
    g=ver or LATEST
    note=next((v.get('note') for v in VERS if v['id']==ver),None)
    banner='<p class="banner">%s</p>'%note if note and slg!='installation' else ''
    full=title+' | '+('Gaug %s '%ver if ver else 'Gaug ')+'Documentation' if title not in('Home',) else 'Gaug Documentation'
    return '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%s</title><meta name="description" content="Gaug documentation: %s.">
<link rel="icon" href="%s"><link rel="stylesheet" href="/style.css">
<script>try{var t=localStorage.getItem("gaug-theme");if(t)document.documentElement.dataset.theme=t}catch(e){}</script>
</head><body%s>
<header id="hdr"></header>
<div class="wrap"><nav id="nav" aria-label="Documentation"></nav><main>%s%s%s</main></div>
<footer aria-hidden="true">Gaug</footer><script src="/partials.js"></script><script src="/site.js"></script></body></html>'''%(full,title.lower(),icon,' data-ver="%s" data-slug="%s"'%(ver,slg) if ver else '',banner,body,pn)
idx=[]
def write(url,html,body):
    d=os.path.join(O,url.strip('/'));os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(html)
    idx.append({'u':url,'x':re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',body)).lower()})
def pnav(lst,pre):
    r=[]
    for n,(s,t,b) in enumerate(lst):
        u=lambda x:pre+(x+'/' if x else '')
        p='<div class="pn">'+('<a href="%s">&larr; %s</a>'%(u(lst[n-1][0]),lst[n-1][1]) if n else '<span></span>')+('<a href="%s">%s &rarr;</a>'%(u(lst[n+1][0]),lst[n+1][1]) if n+1<len(lst) else '')+'</div>'
        r.append(p)
    return r
for (s,t,b),pn in zip(general,pnav(general,'/')):
    u='/'+(s+'/' if s else '');write(u,page(t,b,u,pn=pn),b)
for v in VERS:
    vid=v['id']
    for (s,t,b),pn in zip(VP[vid],pnav(VP[vid],'/%s/'%vid)):
        u='/%s/%s'%(vid,s+'/' if s else '');write(u,page(t,b,u,vid,s,pn),b)
open(O+'/404.html','w').write(page('Page not found','<h1>Page not found</h1><p class="lead">That page does not exist. Try the <a href="/">home page</a> or pick a page from the navigation.</p>','/404/'))
json.dump(idx,open(O+'/search.json','w'))
shutil.copy(R+'/style.css',O+'/style.css');shutil.copy(R+'/site.js',O+'/site.js')
pdata={'latest':LATEST,'versions':[{'id':v['id'],'tag':v['tag']} for v in VERS],
 'general':[[s,t] for s,t,_ in general],
 'pages':{vid:[[s,t] for s,t,_ in VP[vid]] for vid in VP},'logo':logo}
open(O+'/partials.js','w',encoding='utf-8').write('window.GAUG='+json.dumps(pdata,ensure_ascii=False)+';\n')
if __name__=='__main__':
    z='/mnt/user-data/outputs/gaug-docs-site.zip'
    with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as zf:
        for r,ds,fs in os.walk(O):
            ds[:]=[d for d in ds if d not in('__pycache__','.git')]
            for f in fs:
                p=os.path.join(r,f);zf.write(p,os.path.relpath(p,O))
