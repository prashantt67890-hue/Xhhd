#!/usr/bin/env python3
"""Small dependency-free static-site QA checks. Run from project root."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
import json, re, sys, xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1] / 'public'
BASE = 'https://thearwallet.co.im'
class Audit(HTMLParser):
    def __init__(self):
        super().__init__(); self.titles=[]; self.desc=[]; self.canon=[]; self.h1=0; self.ids=set(); self.links=[]; self.jsonld=[]; self.in_title=False; self.script_type=''; self.script_data=''
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='title': self.in_title=True
        if tag=='meta' and a.get('name')=='description': self.desc.append(a.get('content',''))
        if tag=='link' and a.get('rel')=='canonical': self.canon.append(a.get('href',''))
        if tag=='h1': self.h1+=1
        if 'id' in a:
            if a['id'] in self.ids: raise ValueError(f'duplicate id: {a["id"]}')
            self.ids.add(a['id'])
        if tag=='a' and a.get('href'): self.links.append(a['href'])
        if tag=='script' and a.get('type')=='application/ld+json': self.script_type='jsonld'; self.script_data=''
    def handle_endtag(self, tag):
        if tag=='title': self.in_title=False
        if tag=='script' and self.script_type=='jsonld':
            self.jsonld.append(self.script_data); self.script_type=''
    def handle_data(self, data):
        if self.in_title: self.titles.append(data)
        if self.script_type=='jsonld': self.script_data += data

errors=[]; checked=0
html_files=sorted(p for p in ROOT.rglob('*.html') if '404.html' not in str(p))
for f in html_files:
    a=Audit(); a.feed(f.read_text(encoding='utf-8')); rel=f.relative_to(ROOT)
    if not a.titles or not ''.join(a.titles).strip(): errors.append(f'{rel}: missing title')
    if len(a.desc)!=1 or not a.desc[0].strip(): errors.append(f'{rel}: needs one meta description')
    if len(a.canon)!=1: errors.append(f'{rel}: needs one canonical URL')
    if a.h1!=1: errors.append(f'{rel}: expected one H1, found {a.h1}')
    for raw in a.jsonld:
        try: json.loads(raw)
        except Exception as e: errors.append(f'{rel}: invalid JSON-LD: {e}')
    for href in a.links:
        if href.startswith(('https://','http://','mailto:','tel:')) or href.startswith('#') or href.startswith('data:'): continue
        path=urlparse(href).path
        if not path: continue
        target=(ROOT / path.lstrip('/'))
        if path.endswith('/'):
            target=target/'index.html'
        elif not target.exists() and not Path(str(target)+'.html').exists():
            errors.append(f'{rel}: local link target missing: {href}')
    checked+=1
# Validate on-page and cross-page anchor fragments.
page_ids={}
for f in html_files:
    rel=f.relative_to(ROOT).as_posix()
    url='/' if rel=='index.html' else '/' + rel.removesuffix('index.html')
    a=Audit(); a.feed(f.read_text(encoding='utf-8')); page_ids[url]=a.ids
for f in html_files:
    rel=f.relative_to(ROOT).as_posix(); a=Audit(); a.feed(f.read_text(encoding='utf-8'))
    for href in a.links:
        if href.startswith('#'):
            target_url='/' if rel=='index.html' else '/' + rel.removesuffix('index.html')
            fragment=href[1:]
        elif href.startswith('/') and '#' in href:
            target_url,fragment=href.split('#',1)
            if not target_url.endswith('/'): target_url += '/'
        else: continue
        if target_url not in page_ids: errors.append(f'{rel}: anchor target page missing: {href}')
        elif fragment and fragment not in page_ids[target_url]: errors.append(f'{rel}: anchor target id missing: {href}')
# sitemap XML and canonical alignment
try:
    root=ET.parse(ROOT/'sitemap.xml').getroot()
    ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
    locs=[x.text for x in root.findall('s:url/s:loc',ns)]
    if len(locs)!=len(set(locs)): errors.append('sitemap: duplicate URL')
    for loc in locs:
        if not loc.startswith(BASE+'/'): errors.append(f'sitemap: unexpected origin {loc}')
except Exception as e: errors.append(f'sitemap.xml invalid: {e}')
for required in ['robots.txt','sitemap.xml','_headers','assets/css/site.css','assets/js/site.js','assets/images/favicon.svg','assets/images/og-cover.svg','assets/images/og-cover.png','404.html','.htaccess']:
    if not (ROOT/required).exists(): errors.append(f'missing required file: {required}')
print(f'Checked {checked} indexable HTML pages.')
if errors:
    print('FAIL:'); print('\n'.join('- '+e for e in errors)); sys.exit(1)
print('PASS: metadata, H1 count, JSON-LD parsing, local links, sitemap XML and required files.')
print('NOTE: this is source-level QA, not a live deployment, Lighthouse, field Core Web Vitals or formal accessibility test.')
