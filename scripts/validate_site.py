"""Dependency-free build gate for deployed Jekyll output. No network calls."""
import sys, re, json
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree as ET
from html.parser import HTMLParser
from validate_schema import validate_schema
root=Path(sys.argv[1]); domain='https://karandave211.github.io'; errors=[]
class Scan(HTMLParser):
 def __init__(self):super().__init__();self.tags=[]
 def handle_starttag(self,tag,attrs):self.tags.append((tag,dict(attrs)))
def parse(p):s=Scan();s.feed(p.read_text(encoding='utf8'));return s.tags
def dest(url):
 path=unquote(urlsplit(url).path);p=root/path.lstrip('/');return p/'index.html' if path.endswith('/') else p
required=['/','/insights/website-rebuild/','/insights/design-specification-experiment/','/insights/','/services/','/solutions/','/about/','/contact/','/projects/','/resume/','/seo/off-page%20seo/first-backlink-justdial/','/career/internship/bba-guide-digital-marketing-internships/','/marketing/2026/04/08/ai-in-modern-marketing.html','/seo/user%20experience/optimise-contact-page-seo-ux/','/seo/technical%20seo/google-search-console-audit-guide/']
for u in required:
 if not dest(u).is_file():errors.append('Missing route '+u)
if dest('/projects/').is_file():
 tags=parse(dest('/projects/')); target='https://karandave-seo.github.io/#research'
 if not any(t=='meta' and a.get('http-equiv','').lower()=='refresh' and a.get('content')=='0; url='+target for t,a in tags):errors.append('Projects redirect missing or incorrect')
 if not any(t=='a' and a.get('href')==target for t,a in tags):errors.append('Projects redirect fallback missing')
# Retired contact form/confirmation pages remain discoverable only as redirect fallbacks.
contact_target='https://www.linkedin.com/in/karandave-seo'
for route in ['/contact/', '/thank-you/']:
 if not dest(route).is_file():errors.append('Missing retired route redirect '+route);continue
 tags=parse(dest(route))
 if not any(t=='meta' and a.get('http-equiv','').lower()=='refresh' and a.get('content')=='0; url='+contact_target for t,a in tags):errors.append('Contact redirect missing or incorrect '+route)
 if not any(t=='a' and a.get('href')==contact_target for t,a in tags):errors.append('Contact redirect fallback missing '+route)
 if not any(t=='meta' and a.get('name')=='robots' and 'noindex' in a.get('content','') for t,a in tags):errors.append('Retired route still indexable '+route)
 if any(t=='form' for t,a in tags):errors.append('Contact form still present '+route)
for n in ['robots.txt','googlec040b5967763b4f0.html','BingSiteAuth.xml','404.html']:
 if not (root/n).is_file():errors.append('Missing '+n)
try:
 ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'};locs=[n.text for n in ET.parse(root/'sitemap.xml').findall('.//s:loc',ns)];assert locs and len(locs)==len(set(locs))
 for u in locs:
  p=dest(u)
  if not u.startswith(domain+'/') or not p.is_file():errors.append('Invalid sitemap URL '+u);continue
  tags=parse(p);canonical=[a.get('href') for t,a in tags if t=='link' and a.get('rel')=='canonical'];noindex=any(t=='meta' and a.get('name')=='robots' and 'noindex' in a.get('content','') for t,a in tags);redirect=any(t=='meta' and a.get('http-equiv','').lower()=='refresh' for t,a in tags)
  if noindex or redirect or len(canonical)!=1 or unquote(canonical[0])!=unquote(u):errors.append('Sitemap URL not indexable canonical '+u)
  if len(canonical)==1 and not noindex and not redirect:errors.extend(validate_schema(p.read_text(encoding='utf8'),canonical[0]))
 if any(domain+route in locs for route in ['/projects/', '/contact/', '/thank-you/']):errors.append('Unpublished or redirect URL in sitemap')
 for u in ['/', '/insights/', '/services/', '/solutions/', '/about/']:
  if domain+u not in locs:errors.append('Missing sitemap route '+u)
except Exception as e:errors.append('Sitemap parse/validation: '+str(e))
for p in [root/'index.html',*root.glob('insights/**/index.html'),*root.glob('services/**/index.html'),*root.glob('solutions/**/index.html'),root/'about/index.html']:
 if not p.is_file():continue
 tags=parse(p)
 if sum(t=='h1' for t,a in tags)!=1:errors.append('Expected one H1: '+str(p))
 for t,a in tags:
  u=a.get('href') if t in ['a','link'] else a.get('src') if t=='script' else None
  if t in ['a','link','script','img','form']:
   attr={'a':'href','link':'href','script':'src','img':'src','form':'action'}[t]
   if attr in a and (not (a[attr] or '').strip() or (a[attr] or '').strip() in ['#','javascript:void(0)']):errors.append('Blank URL '+str(p)+': '+attr)
  if t=='a' and u and (urlsplit(u).path.rstrip('/')=='/contact') and (not urlsplit(u).netloc or urlsplit(u).netloc=='karandave211.github.io'):errors.append('Retired Contact link '+str(p))
  if u and u.startswith('/') and not u.startswith('//') and not dest(u).is_file():errors.append('Broken link '+str(p)+': '+u)
for p in root.rglob('*.html'):
 for t,a in parse(p):
  if t=='a':
   u=a.get('href') or ''
   if urlsplit(u).path.rstrip('/')=='/contact' and urlsplit(u).netloc in ('','karandave211.github.io'):errors.append('Retired Contact link '+str(p))
if errors:print('\n'.join(errors));sys.exit(1)
print('Build validation passed:',len(locs),'canonical sitemap URLs')
