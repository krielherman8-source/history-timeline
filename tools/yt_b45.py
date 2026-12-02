import re,json,urllib.request,urllib.parse
OK=['Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'byzantine-iconoclasm': 'Byzantine Iconoclasm explained', 'sack-of-constantinople-1204': 'Fourth Crusade sack of Constantinople 1204', 'skanderbeg': 'Skanderbeg history', 'simeon-stylites': 'Simeon Stylites pillar saint', 'marseille-plague-1720': 'Great Plague of Marseille 1720', 'black-hole-of-calcutta-1756': 'Black Hole of Calcutta 1756', 'franklin-kite-1752': 'Benjamin Franklin kite experiment', 'harrison-h4-longitude': 'John Harrison longitude H4', 'herschel-uranus-1781': 'William Herschel discovery of Uranus', 'potemkin-villages-1787': 'Potemkin villages myth', 'macartney-embassy-1793': 'Macartney Embassy 1793 China', 'louis-xvii-lost-dauphin': 'Louis XVII heart DNA', 'mozart-salieri-poisoning': 'Did Salieri kill Mozart', 'nader-shah-delhi-1739': 'Nader Shah sack of Delhi 1739', 'schafer-tibet-expedition-1938': 'Nazi expedition to Tibet 1938', 'iron-man-buddha-from-space': 'meteorite Buddha statue Iron Man', 'tibetan-sky-burial': 'Tibetan sky burial', 'mount-kailash': 'Mount Kailash sacred mountain', 'shanawdithit-beothuk': 'Shanawdithit Beothuk', 'sea-venture-1609': 'Sea Venture shipwreck Bermuda Tempest', 'morant-bay-rebellion-1865': 'Morant Bay Rebellion 1865', 'bonny-and-read-1720': 'Anne Bonny Mary Read pirates', 'historical-jesus': 'historical Jesus evidence', 'star-of-bethlehem': 'Star of Bethlehem astronomy', 'milvian-bridge-vision-312': 'Constantine Milvian Bridge vision', 'roman-dodecahedra': 'Roman dodecahedron mystery', 'hero-aeolipile': 'Hero of Alexandria aeolipile steam engine', 'dura-europos': 'Dura-Europos', 'valerian-captured-260': 'Valerian captured Shapur', 'roman-embassy-han-166': 'Roman embassy to Han China 166', 'yellow-turban-rebellion-184': 'Yellow Turban Rebellion', 'antinous-deified-130': 'Antinous Hadrian'}
import sys,os
retry=len(sys.argv)>1 and sys.argv[1]=='retry'
candidates=json.load(open('videos_b45_candidates.json')) if retry and os.path.exists('videos_b45_candidates.json') else {}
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
  json.dump(candidates,open('videos_b45_candidates.json','w'),ensure_ascii=False,indent=1)
json.dump(candidates,open('videos_b45_candidates.json','w'),ensure_ascii=False,indent=1)
