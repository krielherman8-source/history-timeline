import re,json,urllib.request,urllib.parse
OK=['Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'aryabhata': 'Aryabhata Indian astronomer mathematician', 'bengal-famine-1770': 'Bengal famine 1770 East India Company', 'tipus-tiger': "Tipu's Tiger V&A", 'indian-rope-trick': 'Indian rope trick history', 'thuggee': 'Thuggee history', 'su-song-clock-tower': 'Su Song astronomical clock tower', 'battle-of-hattin-1187': 'Battle of Hattin 1187', 'great-famine-1315': 'Great Famine 1315', 'robin-hood': 'Robin Hood real history', 'irish-great-famine': 'Irish Great Famine potato blight', 'johnstown-flood-1889': 'Johnstown Flood 1889', 'galveston-hurricane-1900': 'Galveston hurricane 1900', 'dreyfus-affair': 'Dreyfus affair explained', 'kola-well-to-hell': 'Kola Superdeep Borehole', 'birkenhead-1852': 'HMS Birkenhead shipwreck', 'ss-mendi-1917': 'SS Mendi sinking 1917', 'sao-jose-slave-ship-1794': 'Sao Jose slave ship wreck Cape Town', 'ss-waratah-1909': 'SS Waratah disappearance', 'pioneer-anomaly': 'Pioneer anomaly explained', 'oh-my-god-particle': 'Oh-My-God particle cosmic ray', '52-hertz-whale': '52 hertz whale loneliest whale', 'uss-cyclops-1918': 'USS Cyclops disappearance', 'el-cid': 'El Cid history', 'peshtigo-fire-1871': 'Peshtigo fire 1871'}
import sys,os
retry=len(sys.argv)>1 and sys.argv[1]=='retry'
candidates=json.load(open('videos_b44_candidates.json')) if retry and os.path.exists('videos_b44_candidates.json') else {}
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
  json.dump(candidates,open('videos_b44_candidates.json','w'),ensure_ascii=False,indent=1)
json.dump(candidates,open('videos_b44_candidates.json','w'),ensure_ascii=False,indent=1)
