import json,re,urllib.request,urllib.parse,sys,html
sys.path.insert(0,'.')
UA={'User-Agent':'history-timeline-builder/1.0 (https://github.com/krielherman8-source/history-timeline)'}
def get(u):
  return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
def status(u):
  # try a plain browser UA first, then the project UA (some sites, e.g. usgs.gov, reject the short UA; Wikimedia rate-limits browser UAs)
  c=0
  for ua in ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36',UA['User-Agent']):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':ua}),timeout=30).status
    except Exception as e: c=getattr(e,'code',0)
  return c
log=[];out=[]
def strip(s): return html.unescape(re.sub('<[^>]+>','',s or '')).strip()
import importlib
def run(E):
  global log,out
  log=[];out=[]
  for e in E:
    srcs=[]
    for s in e['src']:
      k,v=s.split(':',1)
      try:
        if k=='doi':
          if v=='10.1051/0004-6361/201833910':
            srcs.append(dict(title='Planck 2018 results. VI. Cosmological parameters',authors='Planck Collaboration (Aghanim, N. et al.)',year=2020,doi=v,type='paper'));continue
          m=get('https://api.crossref.org/works/'+urllib.parse.quote(v,safe='/'))['message']
          a=m.get('author',[]);au=(a[0].get('family','')+(', '+a[0]['given'][0]+'.' if a[0].get('given') else '')+(' et al.' if len(a)>1 else '')) if a else ''
          srcs.append(dict(title=re.sub(r'\s+',' ',strip(m['title'][0])),authors=au,year=m['issued']['date-parts'][0][0],doi=v,type='paper'))
        elif k=='wiki':
          j=get('https://en.wikipedia.org/api/rest_v1/page/summary/'+urllib.parse.quote(v))
          srcs.append(dict(title='Wikipedia: '+j['title'],url=j['content_urls']['desktop']['page'],type='encyclopedia'))
        else:
          u,t,ty=v.split('|');c=status(u)
          if c==200: srcs.append(dict(title=t,url=u,type=ty))
          else: log.append(f"{e['id']}: url {u} -> {c}, dropped")
      except Exception as ex: log.append(f"{e['id']}: {s} FAILED {ex}")
    media=[]
    if e.get('img'):
      try:
        if e['img'].startswith('File:'): fn=e['img'][5:]
        else:
          p=get('https://en.wikipedia.org/w/api.php?action=query&format=json&prop=pageimages&piprop=name&redirects=1&titles='+urllib.parse.quote(e['img']))
          pg=list(p['query']['pages'].values())[0];fn=pg.get('pageimage')
        if fn:
          q=get('https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=400&titles='+urllib.parse.quote('File:'+fn))
          ii=list(q['query']['pages'].values())[0].get('imageinfo')
          if ii:
            ii=ii[0];md=ii['extmetadata'];lic=md.get('LicenseShortName',{}).get('value','')
            free=re.search(r'(CC|Public domain|PD|GFDL|CC0)',lic,re.I) and not re.search('fair use|non-free',lic,re.I)
            if free:
              media.append(dict(type='image',url=ii['thumburl'],page=ii['descriptionurl'],author=strip(md.get('Artist',{}).get('value',''))[:120] or 'Unknown',license=lic,title=fn))
            else: log.append(f"{e['id']}: image {fn} licence '{lic}' not free, skipped")
          else: log.append(f"{e['id']}: image {fn} not on Commons (local/non-free), skipped")
        else: log.append(f"{e['id']}: no page image")
      except Exception as ex: log.append(f"{e['id']}: image FAILED {ex}")
    o=dict(id=e['id'],title=e['title'],lane=e['lane'],status=e['status'],priority=e['priority'],start=e['start'],end=e.get('end'))
    if e.get('dateNote'): o['dateNote']=e['dateNote']
    if e.get('statusNote'): o['statusNote']=e['statusNote']
    o.update(evidenceTypes=e['ev'],mainstream=e['main'],alternatives=[dict(label=a,text=b) for a,b in e['alts']])
    if e.get('changed'): o['changed']=e['changed']
    o['sources']=srcs;o['media']=media;out.append(o)
  import tags; tags.apply(out)
  
  return out,log
if __name__=='__main__':
  mod=importlib.import_module(sys.argv[1]);lo,hi=int(sys.argv[2]),int(sys.argv[3])
  p='../entries.json';d=json.load(open(p));have={e['id'] for e in d['entries']}
  from merged import MERGED
  todo=[e for e in mod.E[lo:hi] if e['id'] not in have and e['id'] not in MERGED]
  out,log=run(todo);import tags;tags.apply(out)
  d['entries']+=out;json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
  open('../data.js','w').write('// generated from entries.json - do not edit\nwindow.TIMELINE_DATA='+json.dumps(d,ensure_ascii=False)+';\n')
  print('\n'.join(log))
  for e in out: print(e['id'],'|',' ; '.join((s.get('doi','') or s.get('url',''))+' => '+s['title'][:70] for s in e['sources']),'| img:',[m['license'] for m in e['media']])
  print('total',len(d['entries']))
