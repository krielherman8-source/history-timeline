import re,json,urllib.request,urllib.parse
OK=['RNZ', '1News', 'TVNZ', 'France 24 English', 'CNA', 'CNA Insider', 'South China Morning Post', 'The Guardian', 'euronews', 'Parks Canada', 'Canadian Museum of History', 'AFP News Agency', 'Atlas Obscura', 'Great Big Story', 'Tom Scott', 'The New York Times', 'Washington Post', 'The Wall Street Journal', 'Sky News', 'Field Museum', 'Royal Ontario Museum', 'Te Ara', 'Auckland Museum', 'Museum of New Zealand', 'UNESCO', 'Geo History', 'Wion', 'Channel 4 News', 'ITV News', 'Insider','Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'tomyris-cyrus': 'Tomyris queen Cyrus death', 'sarazm': 'Sarazm Tajikistan proto-urban', 'panjakent-divashtich': 'Panjakent Sogdian murals', 'asena-she-wolf': 'Gokturk wolf origin myth', 'dede-korkut-tepegoz': 'Dede Korkut epic', 'yasawi-mausoleum': 'Mausoleum of Khoja Ahmed Yasawi', 'talas-751-paper': 'Battle of Talas 751', 'garni-temple': 'Garni temple Armenia', 'gobustan-centurion-odin': 'Gobustan rock art Azerbaijan', 'ateshgah-baku': 'Ateshgah fire temple Baku', 'dargavs-city-of-the-dead': 'Dargavs city of the dead Ossetia', 'gwanggaeto-stele': 'Gwanggaeto Stele', 'hwarang-segi': 'Hwarang Silla', 'haenyeo-jeju': 'Haenyeo Jeju divers', 'korean-dolmens': 'Gochang Hwasun Ganghwa dolmen', 'munmu-sea-dragon': 'King Munmu underwater tomb', 'princess-bari': 'Princess Bari Korean shaman myth', 'bernardo-carpio': 'Bernardo Carpio legend', 'maria-makiling': 'Maria Makiling legend', 'butuan-balangay': 'Butuan balangay boats', 'darangen-bembaran': 'Darangen Maranao epic', 'rozafa-walled-wife': 'Rozafa castle legend Shkoder', 'master-manole-arta': 'Curtea de Arges monastery Manole legend', 'marko-kraljevic': 'Marko Kraljevic', 'kosem-sultan': 'Kosem Sultan', 'debre-damo-serpent': 'Debre Damo monastery rope', 'ranavalona-i': 'Ranavalona I Madagascar queen', 'duppy-jamaica': 'Jamaican duppy folklore', 'olokun-chained-sea': 'Olokun orisha', 'impundulu-lightning-bird': 'impundulu lightning bird', 'nandi-bear': 'Nandi bear cryptid', 'yeren-wild-man': 'yeren Shennongjia wild man', 'vrillon-southern-tv-1977': 'Southern Television 1977 Vrillon broadcast', 'otokichi-hojunmaru': 'Otokichi Japanese castaway', 'gloria-ramirez-1994': 'Gloria Ramirez toxic lady', 'bennington-triangle': 'Bennington Triangle', 'zeitoun-1968': 'Zeitoun apparition 1968', 'warminster-thing': 'Warminster UFO 1965', 'raelism-baby-eve': 'Raelians clone Eve 2002', 'cadborosaurus': 'Cadborosaurus sea serpent'}
import sys,os
from concurrent.futures import ThreadPoolExecutor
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
fn=sys.argv[2] if len(sys.argv)>2 else 'videos_b49_candidates.json'
candidates={}
with ThreadPoolExecutor(8) as ex:
  for k,hits,err in ex.map(one,Q.items()):
    if hits is None: print(k,err,flush=True); continue
    candidates[k]=hits
    print(k,'->',[(h['channel'],h['title'][:70]) for h in hits[:3]] or 'NONE',flush=True)
json.dump(candidates,open(fn,'w'),ensure_ascii=False,indent=1)
