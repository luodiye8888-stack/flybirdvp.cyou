from pathlib import Path
import re,json,html,urllib.parse,collections,xml.etree.ElementTree as ET
R=Path(__file__).parent
def clean(s):return html.unescape(re.sub('<[^>]+>','',re.sub(r'<(script|style)\b[^>]*>.*?</\1>','',s,flags=re.S)))
def count(s):return len(re.findall('[\u4e00-\u9fff]',clean(s)))
errors=[];rows=[];unique=collections.defaultdict(dict)
pages=list(R.rglob('*.html'))
for p in pages:
 if 'deploy' in p.parts:continue
 s=p.read_text('utf8');name=p.relative_to(R).as_posix()
 for key,pattern in [('title',r'<title>(.*?)</title>'),('description',r'<meta name="description" content="(.*?)"'),('keywords',r'<meta name="keywords" content="(.*?)"'),('h1',r'<h1[^>]*>(.*?)</h1>')]:
  found=re.findall(pattern,s,re.S)
  if len(found)!=1:errors.append([name,key,'count',len(found)])
  if found and p.parent.name=='articles' and p.name!='index.html':
   if found[0] in unique[key]:errors.append([name,key,'duplicate',unique[key][found[0]]])
   unique[key][found[0]]=name
 if '\ufffd' in s:errors.append([name,'replacement character'])
 for raw in re.findall(r'(?:href|src)="([^"]*)"',s):
  u=urllib.parse.urlsplit(raw)
  if u.scheme or raw.startswith('//'):continue
  target=(R/u.path.lstrip('/')) if u.path.startswith('/') else (p.parent/urllib.parse.unquote(u.path) if u.path else p)
  if not target.exists():errors.append([name,'missing link',raw])
  elif u.fragment and target.suffix=='.html' and not re.search(r'id=[\"\']'+re.escape(u.fragment)+r'[\"\']',target.read_text('utf8')):errors.append([name,'missing anchor',raw])
 for schema in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
  try:json.loads(schema)
  except Exception as e:errors.append([name,'JSON-LD',str(e)])
 for tag in re.findall(r'<a\b[^>]*>',s):
  if 'cola.flyvaff.com' in tag and not all(v in tag for v in ['target="_blank"','nofollow','sponsored','noopener']):errors.append([name,'AFF attributes'])
 body=re.search(r'<article class="prose">(.*?)</article>',s,re.S)
 n=count(body[1]) if body else count(s)
 links=set(re.findall(r'href="([^"#]+)',body[1] if body else s))
 if p.parent.name=='articles' and p.name!='index.html':
  if n<3000 or n>5000:errors.append([name,'article Chinese characters',n])
  internal=[v for v in links if not urllib.parse.urlsplit(v).scheme]
  if len(internal)<10:errors.append([name,'internal links',len(internal)])
 if p.parent.name=='downloads' and p.name!='index.html' and n<1500:errors.append([name,'download characters',n])
 rows.append({'page':name,'chinese_characters':n,'links':len(links)})
for f in ['sitemap.xml','rss.xml']:ET.parse(R/f)
for f in ['manifest.json','article-directory.json']:json.loads((R/f).read_text('utf8'))
report={'html_pages':len(rows),'articles':len(unique['title']),'issues':errors,'pages':rows,'browser_validation':'Not performed: local browser origin approval declined. Static checks do not verify rendered layouts or interactive behavior.'}
(R/'audit-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'pages':len(rows),'articles':len(unique['title']),'issues':errors},ensure_ascii=False))
if errors:raise SystemExit(1)
