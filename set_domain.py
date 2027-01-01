# Run once your domain is chosen:  python3 set_domain.py https://yourdomain.com   (safe to run again)
import sys,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
a=sys.argv[1].strip().rstrip('/') if len(sys.argv)==2 else ''
if not re.fullmatch(r'https://([a-z0-9-]+\.)+[a-z]{2,}',a,re.I): sys.exit('Usage: python3 set_domain.py https://yourdomain.com  (https, no path)')
u=a.lower()+'/'
h=open('index.html',encoding='utf-8').read()
h=re.sub(r'<link rel="canonical"[^>]*>|<meta property="og:url"[^>]*>','',h)
h,n=re.subn(r'(<meta property="og:image" content=")[^"]*"',lambda m:m[1]+u+'a/og.jpg"',h)
if n!=1 or '</title>' not in h: sys.exit('index.html metadata not found; nothing changed')
h=h.replace('</title>',f'</title><link rel="canonical" href="{u}"><meta property="og:url" content="{u}">',1)
def save(f,t): open(f,'w',encoding='utf-8',newline='\n').write(t)
save('index.html',h)
save('sitemap.xml',f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{u}</loc></url></urlset>\n')
save('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {u}sitemap.xml\n')
print('Configured for',u,'- now redeploy the underlayer folder.')
