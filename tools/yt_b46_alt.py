import re,json,urllib.request,urllib.parse
OK=['Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'cheyava-falls-2024': 'NASA Perseverance potential biosignature Sapphire Canyon', 'notre-dame-fire-2019': 'how the Notre Dame fire happened', 'aatip-revealed-2017': 'Pentagon secret UFO program New York Times 2017', 'trappist-1-2017': 'TRAPPIST-1 NASA seven Earth-size planets', 'blc1-signal-2020': 'Breakthrough Listen BLC1', 'hope-diamond-curse': 'Hope Diamond Smithsonian', 'gobekli-vulture-stone-2017': 'Gobekli Tepe Younger Dryas comet pillar 43', 'mother-shipton': 'Mother Shipton cave Knaresborough', 'millerites-great-disappointment-1844': 'Millerites William Miller end of the world 1844', 'tenskwatawa-eclipse-1806': 'Tecumseh Tenskwatawa Prophetstown', 'mahdi-of-sudan-1881': 'Siege of Khartoum 1885', 'nowruz': 'Nowruz', 'rumi-and-shams': 'Rumi poet history', 'towers-of-silence': 'Parsi Tower of Silence Mumbai vultures', 'emperor-jimmu-660-bce': 'Kojiki Nihon Shoki Japan mythology', 'hurrem-sultan-roxelana': 'Roxelana Suleiman', 'herxheim-cannibalism': 'Neolithic cannibalism Germany', 'tages-etruscan-prophet': 'Etruscans religion', 'hayk-and-bel': 'Armenia origins legend', 'golden-plates-1827': 'Book of Mormon origins history'}
import sys,os
retry=len(sys.argv)>1 and sys.argv[1]=='retry'
candidates=json.load(open('videos_b46alt_candidates.json')) if retry and os.path.exists('videos_b46alt_candidates.json') else {}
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
  json.dump(candidates,open('videos_b46alt_candidates.json','w'),ensure_ascii=False,indent=1)
json.dump(candidates,open('videos_b46alt_candidates.json','w'),ensure_ascii=False,indent=1)
