import re,json,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor

OK=['PBS Eons','SciShow','Veritasium','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','TED-Ed','Ted-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','PBS NewsHour','DW Documentary','DW News','Al Jazeera English','NASA','NASA Goddard','European Space Agency, ESA','MinuteEarth','Smarthistory','Khan Academy','Scientific American','Vox','Insider','The Guardian','The New York Times','Washington Post','Associated Press','Reuters','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','Stanford','University of Oxford','Cambridge University','Numberphile','HISTORY','Atlas Obscura','Great Big Story','Tom Scott','Fall of Civilizations','CERN','ESO','European Southern Observatory','Fermilab','Anton Petrov','Dr. Becky','Stefan Milo','Miniminuteman','Toldinstone','Invicta','Kings and Generals','Overly Sarcastic Productions']

Q={
 'boring-billion': 'Boring Billion Proterozoic Earth history',
 'carnian-pluvial-episode': 'Carnian Pluvial Episode rained 2 million years dinosaurs',
 'herto-man': 'Herto Man Homo sapiens idaltu Ethiopia',
 'howiesons-poort': 'Howiesons Poort South Africa ostrich eggshell',
 'gavrinis-tomb': 'Gavrinis passage tomb Brittany megalith',
 'valdivia-culture': 'Valdivia culture Ecuador pottery Venus',
 'longshan-culture': 'Longshan culture black pottery China',
 'old-bering-sea': 'Old Bering Sea culture ivory Alaska Chukotka',
 'jerash-gerasa': 'Jerash Gerasa Jordan Roman ruins',
 'chersonesus-taurica': 'Chersonesus Crimea UNESCO ancient Greek',
 'sambor-prei-kuk': 'Sambor Prei Kuk Cambodia UNESCO temples',
 'sijilmasa': 'Sijilmasa Morocco trans-Saharan gold trade',
 'el-tajin': 'El Tajin Pyramid of the Niches Veracruz',
 'ani-armenia': 'Ani Armenia City of 1001 Churches UNESCO',
 'rani-ki-vav': 'Rani ki Vav Patan Gujarat stepwell UNESCO',
 'mitla': 'Mitla Oaxaca Zapotec underground chambers',
 'mrauk-u': 'Mrauk U Arakan Myanmar temples',
 'apep-apophis': 'Apep Apophis Egyptian mythology Ra',
 'oshun-yoruba': 'Osun Osogbo Sacred Grove UNESCO Yoruba',
 'tangaroa': 'Tangaroa Polynesian sea god Rurutu',
 'qilin': 'Qilin giraffe Zheng He Ming dynasty',
 'bake-danuki': 'Tanuki Japanese folklore yokai',
 'barong-and-rangda': 'Barong Rangda Bali dance ritual',
 'tezcatlipoca': 'Tezcatlipoca Aztec smoking mirror god',
 'inkarri-myth': 'Inkarri Inca myth Peru Andes',
 'will-o-the-wisp': 'Will-o-the-wisp ignis fatuus marsh gas',
 'unzen-1792': '1792 Mount Unzen landslide tsunami Japan',
 'dreadnought-hoax-1910': 'Dreadnought hoax 1910 Virginia Woolf',
 'florence-ufo-1954': '1954 Florence UFO Fiorentina stadium angel hair',
 'surtsey-1963': 'Surtsey volcanic island Iceland UNESCO',
 'vajont-dam-1963': 'Vajont Dam disaster 1963 Italy landslide',
 'bhola-cyclone-1970': '1970 Bhola cyclone Bangladesh East Pakistan',
 'skunk-ape': 'Skunk Ape Florida Everglades Myakka',
 'norwegian-spiral-2009': '2009 Norway spiral Bulava missile',
 'bicep2-2014': 'BICEP2 gravitational waves dust Planck',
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
json.dump(candidates,open('videos_b55_candidates.json','w'),ensure_ascii=False,indent=1)
print('Total entries with candidate hits:', sum(1 for v in candidates.values() if v))
