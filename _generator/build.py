import os, shutil, glob
from b1 import *
from b2 import home
from b3 import practice, history
from b4 import visit, notfound, llms
from b5 import area_page
from areas import PAGES
OUT='/workspace/cobblawfirm-gen/site'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT+'/assets/brand')
for f in glob.glob('assets/brand/*'): shutil.copy(f,OUT+'/assets/brand/')
if os.path.exists('assets/og.png'): shutil.copy('assets/og.png',OUT+'/assets/og.png')
css=''.join(open(f).read() for f in sorted(glob.glob('src/s*.css')))
open(OUT+'/assets/styles.css','w').write(css)
shutil.copy('src/script.js',OUT+'/assets/script.js')
for n,fn in [('index.html',home),('practice-areas.html',practice),('our-history.html',history),('visit.html',visit),('404.html',notfound)]:
    open(f'{OUT}/{n}','w').write(fn())
for aid in PAGES:
    open(f"{OUT}/{PAGES[aid]['slug']}",'w').write(area_page(aid))
open(OUT+'/llms.txt','w').write(llms())
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{p}</loc><lastmod>2026-11-30</lastmod></url>' for p in ['','practice-areas.html']+[PAGES[k]['slug'] for k in PAGES]+['our-history.html','visit.html'])+'</urlset>\n')
open(OUT+'/.nojekyll','w').write('')
# generator copy (public, no qa)
g=OUT+'/_generator'; os.makedirs(g+'/src')
for f in ['data.py','areas.py','b1.py','b2.py','b3.py','b4.py','b5.py','build.py','logo.py','og.py','qa_labels.py']: 
    if os.path.exists(f): shutil.copy(f,g)
for f in glob.glob('src/*'): shutil.copy(f,g+'/src/')
print('built')
import subprocess, sys; subprocess.run([sys.executable,'qa_labels.py',OUT],check=True)  # fail on source labels/caveats
