import re,json,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor

OK=['PBS Eons','SciShow','Veritasium','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','TED-Ed','Ted-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','PBS NewsHour','DW Documentary','DW News','Al Jazeera English','NASA','NASA Goddard','European Space Agency, ESA','MinuteEarth','Smarthistory','Khan Academy','Scientific American','Vox','Insider','The Guardian','The New York Times','Washington Post','Associated Press','Reuters','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','Stanford','University of Oxford','Cambridge University','Numberphile','HISTORY','Atlas Obscura','Great Big Story','Tom Scott','Fall of Civilizations','CERN','ESO','European Southern Observatory','Fermilab','Anton Petrov','Dr. Becky','Stefan Milo','Miniminuteman','Toldinstone','Invicta','Kings and Generals','Overly Sarcastic Productions','History of the Earth','INAH TV','American Museum of Natural History','Royal Tyrrell Museum','NHK World-Japan','ABC News (Australia)','The Field Museum','Field Museum','Harvard','Yale','Museum of Natural History','Ancient History Encyclopedia']

Q={
 "sudbury-impact": "Sudbury impact crater Ontario",
 "doushantuo-microfossils": "Doushantuo embryo fossils Ediacaran PBS Eons",
 "rhynie-chert": "Rhynie chert early life on land",
 "jehol-biota": "Jehol feathered dinosaurs China PBS Eons",
 "wadi-al-hitan": "Wadi Al-Hitan Whale Valley Egypt UNESCO",
 "yuanmou-man": "Yuanmou Man early humans China",
 "kapthurin-formation": "Kapthurin Kenya early stone blades Middle Stone Age",
 "minatogawa-people": "Minatogawa Okinawa ancient humans",
 "burzahom": "Burzahom Kashmir Neolithic",
 "pedra-pintada": "Pedra Pintada Amazon ancient rock art Anna Roosevelt",
 "qataban-kingdom": "ancient South Arabia incense kingdoms Yemen",
 "adulis-port": "Adulis Aksum port Eritrea",
 "kangju-kingdom": "Kangju Central Asia Silk Road",
 "teuchitlan-guachimontones": "Guachimontones Teuchitlán Jalisco INAH",
 "langkasuka": "Langkasuka ancient Malay kingdom",
 "dvaravati": "Dvaravati Mon Buddhist Thailand",
 "nanzhao": "Nanzhao kingdom Yunnan",
 "polonnaruwa-kingdom": "Polonnaruwa Sri Lanka UNESCO",
 "jolof-empire": "Jolof Empire Wolof Senegal",
 "lunda-empire": "Lunda Empire Central Africa",
 "pazuzu": "Pazuzu Mesopotamian demon British Museum",
 "teshub-kumarbi": "Hittite mythology Kumarbi Teshub",
 "keyumars": "Keyumars Shahnameh Zoroastrian first human",
 "yemoja": "Yemoja Yemaya Yoruba orisha Smithsonian",
 "nyikang": "Shilluk Nyikang South Sudan",
 "camazotz": "Camazotz Maya death bat Popol Vuh",
 "supay": "Supay Inca underworld",
 "anhanga": "Anhanga Brazilian folklore",
 "dewi-sri": "Dewi Sri rice goddess Java Bali",
 "bathala": "Bathala Tagalog mythology Philippines",
 "kikai-akahoya-eruption": "Kikai Akahoya eruption Japan",
 "great-hurricane-1780": "Great Hurricane of 1780 deadliest",
 "yellow-river-flood-1887": "1887 Yellow River flood China",
 "haiyuan-earthquake-1920": "1920 Haiyuan earthquake China",
 "buss-island": "phantom islands maps Buss Island",
 "oera-linda-book": "Oera Linda Book",
 "nampa-figurine": "Nampa figurine Idaho",
 "de-loys-ape": "De Loys ape South America",
 "wonsan-sunchon-ufo-1952": "1952 UFO wave flying saucers HISTORY",
 "passaic-ufo-photographs-1952": "Passaic UFO photos 1952"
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
json.dump(candidates,open('videos_b57_candidates.json','w'),ensure_ascii=False,indent=1)
print('Total entries with candidate hits:', sum(1 for v in candidates.values() if v))
