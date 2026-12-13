import re,json,urllib.request,urllib.parse
OK=['Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'pate-island-famao': 'Zheng He Africa Kenya Chinese descendants', 'socotra-hoq-cave': 'Socotra island', 'poompuhar-submerged': 'Poompuhar underwater', 'shwedagon-hair-relics': 'Shwedagon Pagoda history', 'mount-popa-nats': 'Mount Popa nat spirits Myanmar', 'hoan-kiem-turtle-sword': 'Hoan Kiem turtle Hanoi', 'kathmandu-lake-manjushri': 'Kathmandu valley lake Manjushri', 'calcutta-cyclone-1737': '1737 Calcutta cyclone', 'bonbibi-sundarbans': 'Bonbibi Sundarbans tiger', 'chandraketugarh': 'Chandraketugarh', 'romuva-prussian-sanctuary': 'Baltic paganism Prussians', 'perkunas-thunder-god': 'Perkunas thunder god', 'mari-basque-goddess': 'Basque mythology Mari', 'red-bay-basque-whalers': 'Red Bay Basque whalers San Juan', 'gutasaga-tjelvar': 'Gotland history Gutasaga', 'hekla-gateway-to-hell': 'Hekla volcano gateway to hell', 'gediminas-iron-wolf': 'Vilnius founding Gediminas', 'visby-1361-mass-graves': 'Battle of Visby 1361 armour', 'uritorco-erks': 'Cerro Uritorco UFO', 'hitler-argentina-escape-myth': 'Hitler escape Argentina myth', 'difunta-correa': 'Difunta Correa', 'gauchito-gil': 'Gauchito Gil', 'nahuelito-1922': 'Nahuelito', 'tarawera-phantom-canoe-1886': 'Tarawera eruption 1886', 'pink-white-terraces-search': 'Pink and White Terraces', 'ka-mate-te-rauparaha': 'Ka Mate haka Te Rauparaha history', 'parihaka-1881': 'Parihaka', 'rua-kenana-new-jerusalem': 'Rua Kenana Maungapohatu', 'sikhote-alin-1947': 'Sikhote-Alin meteorite', 'carancas-2007': 'Carancas meteorite', 'anjikuni-vanishing-village-1930': 'Angikuni lake village disappearance', 'makandal-1758': 'Makandal Haiti', 'shibam-hadhramaut': 'Shibam Yemen mud skyscrapers', 'aral-sea-kerderi': 'Aral Sea disaster', 'sverdlovsk-anthrax-1979': 'Sverdlovsk anthrax leak 1979', 'eastern-queendom-mosuo': 'Mosuo matriarchal China'}
import sys,os
retry=len(sys.argv)>1 and sys.argv[1]=='retry'
candidates=json.load(open('videos_b47_candidates.json')) if retry and os.path.exists('videos_b47_candidates.json') else {}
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
  json.dump(candidates,open('videos_b47_candidates.json','w'),ensure_ascii=False,indent=1)
json.dump(candidates,open('videos_b47_candidates.json','w'),ensure_ascii=False,indent=1)
