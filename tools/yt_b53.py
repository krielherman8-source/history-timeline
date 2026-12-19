import re,json,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor

OK=['PBS Eons','SciShow','Veritasium','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','TED-Ed','Ted-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','PBS NewsHour','DW Documentary','DW News','Al Jazeera English','NASA','NASA Goddard','European Space Agency, ESA','MinuteEarth','Smarthistory','Khan Academy','Scientific American','Vox','Insider','The Guardian','The New York Times','Washington Post','Associated Press','Reuters','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','Stanford','University of Oxford','Cambridge University','Numberphile','HISTORY','Atlas Obscura','Great Big Story','Tom Scott','Fall of Civilizations','CERN','ESO','European Southern Observatory','Fermilab','Anton Petrov','Dr. Becky']

Q={
 'oxus-treasure': 'Oxus Treasure British Museum Persia',
 'maya-blue-pigment': 'Maya Blue pigment ancient chemistry',
 'banu-musa-devices': 'Banu Musa Book of Ingenious Devices automata',
 'sn-1006-supernova': 'SN 1006 supernova brightest star history',
 'catalan-atlas-1375': 'Catalan Atlas Mansa Musa map',
 'great-comet-1577': 'Great Comet 1577 Tycho Brahe',
 'transit-of-venus-1761': 'Transit of Venus 1761 1769 Captain Cook',
 'phrenology-gall-1796': 'Phrenology history brain science',
 'new-madrid-earthquakes-1811': 'New Madrid earthquakes 1811 1812 Mississippi',
 'great-stink-1858': 'Great Stink London 1858 Bazalgette sewers',
 'hms-challenger-1872': 'HMS Challenger expedition oceanography',
 'bone-wars-1877': 'Bone Wars Cope Marsh dinosaurs PBS Eons',
 'lysenkoism-1935': 'Lysenkoism Soviet genetics history',
 'project-habakkuk-1943': 'Project Habakkuk pykrete ice aircraft carrier',
 'pont-saint-esprit-1951': 'Pont Saint Esprit 1951 cursed bread',
 'lituya-bay-megatsunami-1958': 'Lituya Bay 1958 megatsunami Alaska',
 'project-west-ford-1963': 'Project West Ford copper needles space',
 'project-azorian-1974': 'Project Azorian Glomar Explorer CIA submarine',
 'benveniste-water-memory-1988': 'water memory Jacques Benveniste James Randi',
 'taos-hum-1993': 'Taos Hum mysterious sound New Mexico',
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
json.dump(candidates,open('videos_b53_candidates.json','w'),ensure_ascii=False,indent=1)
print('Total entries with candidate hits:', sum(1 for v in candidates.values() if v))
