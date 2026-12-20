import re,json,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor

OK=['PBS Eons','SciShow','Veritasium','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','TED-Ed','Ted-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','PBS NewsHour','DW Documentary','DW News','Al Jazeera English','NASA','NASA Goddard','European Space Agency, ESA','MinuteEarth','Smarthistory','Khan Academy','Scientific American','Vox','Insider','The Guardian','The New York Times','Washington Post','Associated Press','Reuters','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','Stanford','University of Oxford','Cambridge University','Numberphile','HISTORY','Atlas Obscura','Great Big Story','Tom Scott','Fall of Civilizations','CERN','ESO','European Southern Observatory','Fermilab','Anton Petrov','Dr. Becky']

Q={
 'azolla-event': 'Azolla event Arctic fern Eocene climate',
 'omo-remains': 'Omo Kibish Homo sapiens fossils Ethiopia',
 'dufuna-canoe': 'Dufuna canoe Nigeria oldest boat Africa',
 'saqqaq-culture': 'Saqqaq culture Greenland ancient DNA Paleo-Eskimo',
 'coopers-ferry-site': 'Cooper\'s Ferry Idaho 16000 years ago first Americans',
 'meadowcroft-rockshelter': 'Meadowcroft Rockshelter pre-Clovis',
 'brewarrina-fish-traps': 'Brewarrina fish traps Baiame Ngunnhu',
 'arzhan-kurgans': 'Arzhan Scythian kurgan Tuva gold',
 'musawwarat-es-sufra': 'Musawwarat es Sufra Meroe Sudan temple',
 'sanchi-stupa': 'Sanchi Great Stupa Ashoka',
 'barabar-caves': 'Barabar caves Ashoka polished granite',
 'arikamedu': 'Arikamedu Roman trade India port',
 'kizil-caves': 'Kizil caves Kucha Buddhist murals Silk Road',
 'loulan-kingdom': 'Loulan kingdom Tarim Silk Road ruins',
 'marquesas-settlement': 'Marquesas Islands Polynesian settlement tiki',
 'uxmal': 'Uxmal Maya city Pyramid of the Magician',
 'kaminaljuyu': 'Kaminaljuyu Guatemala Maya',
 'tierradentro-hypogea': 'Tierradentro hypogea Colombia tombs',
 'quimbaya-artifacts': 'Quimbaya treasure gold Colombia poporo',
 'white-lady-brandberg': 'White Lady Brandberg rock painting Namibia',
 'dighton-rock': 'Dighton Rock Massachusetts petroglyphs',
 'newport-tower': 'Newport Tower Rhode Island stone mill Vikings',
 'dare-stones': 'Dare Stones Roanoke hoax',
 'sandy-island-phantom': 'Sandy Island phantom island Coral Sea 2012',
 'crocker-land': 'Crocker Land Peary mirage Arctic',
 'eldgja-eruption-939': 'Eldgjá eruption Iceland 939',
 'maunder-minimum': 'Maunder Minimum sunspots Little Ice Age',
 'bob-lazar-1989': 'Bob Lazar Area 51 claims',
 'te-lapa-lights': 'te lapa Polynesian navigation flashing lights',
 'kotosh-crossed-hands': 'Kotosh temple crossed hands Peru',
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
json.dump(candidates,open('videos_b54_candidates.json','w'),ensure_ascii=False,indent=1)
print('Total entries with candidate hits:', sum(1 for v in candidates.values() if v))
