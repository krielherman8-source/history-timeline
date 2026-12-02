import re,json,urllib.request,urllib.parse
OK=['Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'roman-dodecahedra': 'Roman dodecahedron Smithsonian', 'harrison-h4-longitude': 'Royal Museums Greenwich Harrison H4', 'herschel-uranus-1781': 'Royal Museums Greenwich William Herschel Uranus', 'star-of-bethlehem': 'TED-Ed Star of Bethlehem', 'historical-jesus': 'Did Jesus exist historian', 'dura-europos': 'Dura Europos synagogue paintings', 'hero-aeolipile': 'Ancient Greek steam engine Hero', 'skanderbeg': 'Skanderbeg Albania national hero documentary', 'sack-of-constantinople-1204': '1204 sack of Constantinople crusade documentary', 'sea-venture-1609': 'Sea Venture 1609 Bermuda', 'tibetan-sky-burial': 'sky burial Tibet documentary', 'marseille-plague-1720': 'Marseille plague 1720 documentary', 'yellow-turban-rebellion-184': 'Yellow Turban Rebellion Han dynasty history', 'valerian-captured-260': 'Emperor Valerian Shapur captured history', 'louis-xvii-lost-dauphin': 'Louis XVII lost dauphin', 'byzantine-iconoclasm': 'Iconoclasm Byzantine art Smarthistory', 'macartney-embassy-1793': 'Qianlong letter George III Macartney', 'potemkin-villages-1787': 'Potemkin village Catherine the Great Crimea', 'milvian-bridge-vision-312': 'Constantine conversion Milvian Bridge history', 'schafer-tibet-expedition-1938': 'SS expedition Tibet Schafer'}
import sys,os
retry=len(sys.argv)>1 and sys.argv[1]=='retry'
candidates=json.load(open('videos_b45alt_candidates.json')) if retry and os.path.exists('videos_b45alt_candidates.json') else {}
for k,q in Q.items():
  if retry and candidates.get(k): continue
  try:
    h=urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/results?search_query='+urllib.parse.quote(q),headers={'User-Agent':'Mozilla/5.0','Accept-Language':'en'}),timeout=30).read().decode()
  except Exception as e:
    print(k,'SEARCH FAIL',e); continue
  ids=list(dict.fromkeys(re.findall(r'"videoId":"([\w-]{11})"',h)))[:10]
  hits=[]
  for i in ids:
    try: o=json.load(urllib.request.urlopen('https://www.youtube.com/oembed?format=json&url='+urllib.parse.quote('https://www.youtube.com/watch?v='+i),timeout=20))
    except Exception: continue
    if any(o.get('author_name','').lower()==a.lower() or o.get('author_name','').lower().startswith(a.lower()) for a in OK):
      hits.append(dict(type='video',url='https://www.youtube.com/watch?v='+i,title=o['title'],channel=o['author_name']))
  candidates[k]=(candidates.get(k) or [])+hits
  print(k, '->', [(h['channel'], h['title'][:70]) for h in hits[:3]] or 'NONE', flush=True)
  json.dump(candidates,open('videos_b45alt_candidates.json','w'),ensure_ascii=False,indent=1)
json.dump(candidates,open('videos_b45alt_candidates.json','w'),ensure_ascii=False,indent=1)
