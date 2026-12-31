import re,json,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor

OK=['PBS Eons','SciShow','Veritasium','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','TED-Ed','Ted-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','PBS NewsHour','DW Documentary','DW News','Al Jazeera English','NASA','NASA Goddard','European Space Agency, ESA','MinuteEarth','Smarthistory','Khan Academy','Scientific American','Vox','Insider','The Guardian','The New York Times','Washington Post','Associated Press','Reuters','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','Stanford','University of Oxford','Cambridge University','Numberphile','HISTORY','Atlas Obscura','Great Big Story','Tom Scott','Fall of Civilizations','CERN','ESO','European Southern Observatory','Fermilab','Anton Petrov','Dr. Becky','Stefan Milo','Miniminuteman','Toldinstone','Invicta','Kings and Generals','Overly Sarcastic Productions','History of the Earth','INAH TV','American Museum of Natural History','Royal Tyrrell Museum','NHK World-Japan','ABC News (Australia)','The Field Museum','Field Museum','Harvard','Yale','Museum of Natural History','Ancient History Encyclopedia']

Q={
 "acasta-gneiss": "oldest rocks on Earth Acasta Gneiss",
 "gunflint-chert": "Gunflint chert early microfossils",
 "popigai-impact": "Popigai crater diamonds Siberia",
 "messel-pit": "Messel Pit UNESCO fossils",
 "ashfall-fossil-beds": "Ashfall Fossil Beds Nebraska",
 "lantian-man": "Lantian Man Homo erectus China",
 "chongoni-rock-art": "Chongoni Rock Art Area UNESCO",
 "qesem-cave": "Qesem Cave early humans fire",
 "jeulmun-pottery": "Korean Neolithic Jeulmun pottery",
 "liao-dynasty": "Liao dynasty Khitan Kings and Generals",
 "ahom-kingdom": "Ahom kingdom Assam history",
 "zenu": "Zenú Colombia gold Museo del Oro",
 "lucayan-people": "Lucayan people Bahamas",
 "ternate-sultanate": "Spice Islands Maluku cloves history",
 "damballa": "Haitian Vodou Smithsonian",
 "itzamna": "Maya gods Itzamna",
 "cihuateteo": "Cihuateotl Aztec Metropolitan Museum",
 "ruaumoko": "Māori Rūaumoko earthquakes",
 "alaska-earthquake-1964": "1964 Alaska earthquake PBS",
 "novarupta-1912": "Novarupta 1912 Katmai eruption National Park",
 "kammerer-midwife-toad": "Kammerer midwife toad",
 "quivira": "Coronado Quivira Wichita",
 "counter-earth": "Counter-Earth other side of the Sun",
 "saola-1992": "saola Asian unicorn BBC",
 "solid-muldoon": "Solid Muldoon petrified man",
 "calico-early-man": "Calico Early Man Site Leakey"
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
json.dump(candidates,open('videos_b58_candidates.json','w'),ensure_ascii=False,indent=1)
print('Total entries with candidate hits:', sum(1 for v in candidates.values() if v))
