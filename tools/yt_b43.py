import re,json,urllib.request,urllib.parse
OK=['Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'goree-house-of-slaves': 'Goree island House of Slaves', 'kondoa-rock-art': 'Kondoa rock art Tanzania', 'darvaza-crater': 'Darvaza gas crater door to hell', 'mes-aynak': 'Mes Aynak Buddhist city copper', 'prince-philip-movement': 'Prince Philip movement Vanuatu', 'great-frost-1709': 'Great Frost 1709', 'cock-lane-ghost': 'Cock Lane ghost', 'affair-of-the-necklace': 'Affair of the Diamond Necklace', 'dark-day-1780': 'New England Dark Day 1780', 'montgolfier-first-flight': 'Montgolfier balloon first flight 1783', 'hutton-siccar-point': 'Siccar Point Hutton unconformity', 'hubble-deep-field-1995': 'Hubble Deep Field', 'enceladus-plumes-2005': 'Enceladus plumes Cassini ocean', 'pluto-reclassified-2006': 'why Pluto is not a planet', 'mh370-2014': 'MH370 disappearance explained', 'atacama-skeleton': 'Atacama skeleton Ata genome', 'ancient-apocalypse-2022': 'Ancient Apocalypse Graham Hancock archaeologist', 'stonehenge-altar-stone': 'Stonehenge Altar Stone Scotland', 'k2-18b-dms': 'K2-18b dimethyl sulfide Webb'}
import sys,os
retry=len(sys.argv)>1 and sys.argv[1]=='retry'
candidates=json.load(open('videos_b43_candidates.json')) if retry and os.path.exists('videos_b43_candidates.json') else {}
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
  json.dump(candidates,open('videos_b43_candidates.json','w'),ensure_ascii=False,indent=1)
json.dump(candidates,open('videos_b43_candidates.json','w'),ensure_ascii=False,indent=1)
