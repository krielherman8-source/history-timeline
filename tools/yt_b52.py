import re,json,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor

OK=['PBS Eons','SciShow','Veritasium','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','TED-Ed','Ted-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','PBS NewsHour','DW Documentary','DW News','Al Jazeera English','NASA','NASA Goddard','European Space Agency, ESA','MinuteEarth','Smarthistory','Khan Academy','Scientific American','Vox','Insider','The Guardian','The New York Times','Washington Post','Associated Press','Reuters','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','Stanford','University of Oxford','Cambridge University','Numberphile','HISTORY','Atlas Obscura','Great Big Story','Tom Scott','Fall of Civilizations','CERN','ESO','European Southern Observatory','Fermilab','Anton Petrov','Dr. Becky']

Q={
 'francevillian-biota': 'Francevillian biota 2.1 billion years Gabon',
 'deccan-traps': 'Deccan Traps dinosaurs extinction PBS Eons',
 'olorgesailie-basin': 'Olorgesailie Kenya stone age Smithsonian',
 'panga-ya-saidi-mtoto': 'Panga ya Saidi oldest human burial Africa',
 'el-sidron-neanderthals': 'El Sidron Neanderthal dental plaque medicine',
 'warratyi-rock-shelter': 'Warratyi rock shelter Australia Flinders Ranges',
 'chiquihuite-cave': 'Chiquihuite Cave Mexico pre-Clovis',
 'koonalda-cave': 'Koonalda Cave Nullarbor finger flutings',
 'takarkori-rock-shelter': 'Takarkori Green Sahara ancient DNA',
 'windover-bog': 'Windover Bog Florida 8000 year old',
 'hemudu-culture': 'Hemudu culture China rice stilt houses',
 'barnenez-cairn': 'Cairn of Barnenez Brittany megalith',
 'monte-d-accoddi': 'Monte d Accoddi Sardinia ziggurat',
 'periplus-erythraean-sea': 'Periplus of the Erythraean Sea Indian Ocean trade',
 'begram-hoard': 'Begram ivories hoard Afghanistan',
 'hatra-city-of-sun': 'Hatra Iraq UNESCO',
 'st-christopher-cynocephalus': 'Saint Christopher dog headed cynocephalus',
 'st-ursula-11000-virgins': 'Saint Ursula 11000 virgins Cologne',
 'faxian-pilgrimage': 'Faxian pilgrimage China India',
 'bodhidharma-shaolin': 'Bodhidharma Zen Shaolin history',
 'opera-ftl-neutrinos-2011': 'OPERA faster than light neutrinos CERN',
 'anita-antarctic-pulses-2016': 'ANITA Antarctica parallel universe NASA',
 'betelgeuse-great-dimming-2019': 'Betelgeuse Great Dimming dust cloud ESO',
 'museum-bible-scroll-forgeries-2020': 'Museum of the Bible Dead Sea Scrolls forgeries',
 'lk-99-superconductor-2023': 'LK-99 superconductor explained',
 'amazon-upano-valley-2024': 'Upano Valley Amazon lost city LiDAR Ecuador',
 'dark-oxygen-2024': 'dark oxygen seafloor polymetallic nodules',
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
      print(k,'->',[(h['channel'],h['title'][:70]) for h in hits[:3]],flush=True)
json.dump(candidates,open('videos_b52_candidates.json','w'),ensure_ascii=False,indent=1)
print('Total entries with candidate hits:', sum(1 for v in candidates.values() if v))
