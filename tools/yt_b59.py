import re,json,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor

OK=['PBS Eons','SciShow','Veritasium','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','TED-Ed','Ted-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','PBS NewsHour','DW Documentary','DW News','Al Jazeera English','NASA','NASA Goddard','European Space Agency, ESA','MinuteEarth','Smarthistory','Khan Academy','Scientific American','Vox','Insider','The Guardian','The New York Times','Washington Post','Associated Press','Reuters','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','Stanford','University of Oxford','Cambridge University','Numberphile','HISTORY','Atlas Obscura','Great Big Story','Tom Scott','Fall of Civilizations','CERN','ESO','European Southern Observatory','Fermilab','Anton Petrov','Dr. Becky','Stefan Milo','Miniminuteman','Toldinstone','Invicta','Kings and Generals','Overly Sarcastic Productions','History of the Earth','INAH TV','American Museum of Natural History','Royal Tyrrell Museum','NHK World-Japan','ABC News (Australia)','The Field Museum','Field Museum','Harvard','Yale','Museum of Natural History','Ancient History Encyclopedia']

Q={
 "isua-greenstone-belt": "Isua Greenland earliest life",
 "mistaken-point": "Mistaken Point UNESCO fossils",
 "cerro-ballena": "Cerro Ballena whales Smithsonian",
 "tautavel-man": "Tautavel Man Arago",
 "shulgan-tash-cave": "Shulgan-Tash cave paintings UNESCO",
 "taima-taima": "Taima-Taima Venezuela",
 "lapa-do-santo": "Lapa do Santo Lagoa Santa",
 "tadrart-acacus": "Tadrart Acacus UNESCO",
 "sultanate-of-sulu": "Sultanate of Sulu history",
 "sultanate-of-darfur": "Sultanate of Darfur",
 "charrua": "Charrúa Uruguay",
 "canari": "Cañari Ecuador Ingapirca",
 "semar": "Semar wayang UNESCO",
 "bulul": "Bulul Ifugao",
 "ekeko": "Ekeko Alasitas Bolivia",
 "kurma": "Kurma Vishnu tortoise",
 "ixchel": "Ixchel Maya goddess",
 "palden-lhamo": "Palden Lhamo Tibetan",
 "china-floods-1931": "1931 Yangtze floods China",
 "burchardi-flood-1634": "Burchardi flood 1634",
 "agadir-earthquake-1960": "1960 Agadir earthquake",
 "mount-lamington-1951": "Mount Lamington 1951 eruption",
 "casket-letters": "Mary Queen of Scots Casket Letters",
 "arecibo-message-1974": "Arecibo message NASA",
 "longyou-caves": "Longyou Caves",
 "laotian-rock-rat": "Laotian rock rat",
 "yucahu": "Taíno religion Smithsonian"
}

def one(kq):
  k,q=kq
  try:
    h=urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/results?search_query='+urllib.parse.quote(q),headers={'User-Agent':'Mozilla/5.0','Accept-Language':'en'}),timeout=30).read().decode()
  except Exception as e:
    return k,None,'SEARCH FAIL %s'%e
  ids=list(dict.fromkeys(re.findall(r'"videoId":"([\w-]{11})"',h)))[:10]
  hits=[]
  for i in ids:
    try: o=json.load(urllib.request.urlopen('https://www.youtube.com/oembed?format=json&url='+urllib.parse.quote('https://www.youtube.com/watch?v='+i),timeout=20))
    except Exception: continue
    if any(o.get('author_name','').lower()==a.lower() or o.get('author_name','').lower().startswith(a.lower()) for a in OK):
      hits.append(dict(type='video',url='https://www.youtube.com/watch?v='+i,title=o['title'],channel=o['author_name']))
  return k,hits,''

candidates={}
with ThreadPoolExecutor(8) as ex:
  for k,hits,err in ex.map(one,Q.items()):
    if hits is None: print(k,err,flush=True); continue
    candidates[k]=hits
    if hits:
      print(k,'->',[(h['channel'],h['title'][:75],h['url']) for h in hits[:3]],flush=True)
json.dump(candidates,open('videos_b59_candidates.json','w'),ensure_ascii=False,indent=1)
print('Total entries with candidate hits:', sum(1 for v in candidates.values() if v))
