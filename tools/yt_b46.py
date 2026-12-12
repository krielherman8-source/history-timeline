import re,json,urllib.request,urllib.parse
OK=['Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'rostam-and-sohrab': 'Rostam and Sohrab Shahnameh', 'nowruz': 'Nowruz Persian New Year history', 'mazdak-movement': 'Mazdak Sasanian', 'jalali-calendar-1079': 'Omar Khayyam calendar', 'rumi-and-shams': 'Rumi Shams Tabrizi', 'towers-of-silence': 'Zoroastrian Towers of Silence vultures', 'chogha-zanbil': 'Chogha Zanbil ziggurat', 'bam-earthquake-2003': 'Bam earthquake 2003 citadel', 'hayk-and-bel': 'Hayk Armenian legend', 'millerites-great-disappointment-1844': 'Great Disappointment 1844 Millerites', 'golden-plates-1827': 'Joseph Smith golden plates history', 'joanna-southcott-box': 'Joanna Southcott box', 'ann-lee-shakers-1774': 'Shakers Ann Lee history', 'tenskwatawa-eclipse-1806': 'Tenskwatawa eclipse 1806', 'mahdi-of-sudan-1881': 'Mahdi Sudan Khartoum Gordon', 'pai-marire-1862': 'Pai Marire Te Ua Haumene', 'nat-turner-1831': 'Nat Turner rebellion', 'handsome-lake-1799': 'Handsome Lake Seneca prophet', 'rosetta-philae-2014': 'Rosetta Philae comet landing', 'notre-dame-fire-2019': 'Notre-Dame fire 2019', 'cheyava-falls-2024': 'Cheyava Falls Perseverance leopard spots', 'blc1-signal-2020': 'BLC1 signal Proxima Centauri', 'nineveh-under-jonahs-shrine-2017': 'Nineveh palace under Jonah shrine Mosul', 'trappist-1-2017': 'TRAPPIST-1 seven planets', 'gobekli-vulture-stone-2017': 'Gobekli Tepe vulture stone', 'aatip-revealed-2017': 'AATIP New York Times 2017 Pentagon UFO', 'bennu-sample-2023': 'OSIRIS-REx Bennu sample results', 'priams-treasure-1873': 'Priam treasure Schliemann', 'hope-diamond-curse': 'Hope Diamond curse', 'herxheim-cannibalism': 'Herxheim Neolithic cannibalism', 'emperor-jimmu-660-bce': 'Emperor Jimmu founding of Japan', 'hurrem-sultan-roxelana': 'Hurrem Sultan Roxelana', 'mother-shipton': 'Mother Shipton prophecies', 'cocaine-mummies-1992': 'cocaine mummies Egypt', 'evliya-celebi-seyahatname': 'Evliya Celebi traveler', 'tages-etruscan-prophet': 'Etruscan haruspicy liver Piacenza'}
import sys,os
retry=len(sys.argv)>1 and sys.argv[1]=='retry'
candidates=json.load(open('videos_b46_candidates.json')) if retry and os.path.exists('videos_b46_candidates.json') else {}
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
  json.dump(candidates,open('videos_b46_candidates.json','w'),ensure_ascii=False,indent=1)
json.dump(candidates,open('videos_b46_candidates.json','w'),ensure_ascii=False,indent=1)
