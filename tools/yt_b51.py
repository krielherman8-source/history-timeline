import re,json,urllib.request,urllib.parse
OK=['RNZ', '1News', 'TVNZ', 'France 24 English', 'CNA', 'CNA Insider', 'South China Morning Post', 'The Guardian', 'euronews', 'Parks Canada', 'Canadian Museum of History', 'AFP News Agency', 'Atlas Obscura', 'Great Big Story', 'Tom Scott', 'The New York Times', 'Washington Post', 'The Wall Street Journal', 'Sky News', 'Field Museum', 'Royal Ontario Museum', 'Te Ara', 'Auckland Museum', 'Museum of New Zealand', 'UNESCO', 'Geo History', 'Wion', 'Channel 4 News', 'ITV News', 'Insider','Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'numidian-royal-mausolea': 'Medracen Tomb of the Christian Woman Algeria', 'kerkouane': 'Kerkouane Punic city Tunisia', 'jugurtha-city-for-sale': 'Jugurthine War Jugurtha Rome', 'aisha-qandisha': 'Aisha Qandisha Morocco', 'gnawa-lila': 'Gnawa music lila Morocco', 'ourique-miracle-1139': 'Battle of Ourique miracle', 'san-borondon': 'San Borondon phantom island', 'santa-compana': 'Santa Compana Galicia', 'iruna-veleia-inscriptions': 'Iruña-Veleia', 'caucasian-albanian-palimpsest': 'Caucasian Albanian script palimpsest Sinai', 'queen-tamar-grave': 'Queen Tamar Georgia', 'ungern-sternberg-1921': 'Ungern-Sternberg Bloody Baron Mongolia', 'flaming-cliffs-eggs': 'Flaming Cliffs dinosaur eggs Andrews', 'tibetan-srinmo': 'Jokhang Songtsen Gampo demoness', 'zhangzhung': 'Zhang Zhung Tibet', 'wabar-craters': 'Wabar craters meteorite', 'eves-tomb-jeddah': 'Tomb of Eve Jeddah', 'caguana-ceremonial-site': 'Caguana Taino ceremonial park', 'hatuey-1512': 'Hatuey Taino chief', 'enriquillo-revolt': 'Enriquillo Taino revolt', 'garifuna-exile-1797': 'Garifuna history Roatan 1797', 'bussa-rebellion-1816': 'Bussa rebellion Barbados 1816', 'pitch-lake-legend': 'Pitch Lake Trinidad', 'head-smashed-in': 'Head-Smashed-In Buffalo Jump', 'frank-slide-1903': 'Frank Slide 1903', 'grey-owl-belaney': 'Grey Owl Archie Belaney', 'mad-trapper-1932': 'Mad Trapper of Rat River', 'bell-island-boom-1978': 'Bell Island boom 1978', 'afonso-i-kongo': 'Afonso I Kongo kingdom', 'bar-kokhba-letters': 'Bar Kokhba letters Cave of Letters', 'saint-patrick-snakes': 'Saint Patrick snakes Ireland history', 'hoxne-hoard': 'Hoxne Hoard British Museum', 'ilopango-tbj-eruption': 'Ilopango eruption 431 Maya', 'cuicuilco-xitle': 'Cuicuilco pyramid', 'basel-stralsund-sky-battles': '1561 Nuremberg 1566 Basel sky phenomenon', 'robertson-panel-1953': 'Robertson Panel 1953 UFO CIA', 'hynek-swamp-gas-1966': 'Hynek swamp gas Michigan 1966'}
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
fn=sys.argv[2] if len(sys.argv)>2 else 'videos_b51_candidates.json'
candidates={}
with ThreadPoolExecutor(8) as ex:
  for k,hits,err in ex.map(one,Q.items()):
    if hits is None: print(k,err,flush=True); continue
    candidates[k]=hits
    print(k,'->',[(h['channel'],h['title'][:70]) for h in hits[:3]] or 'NONE',flush=True)
json.dump(candidates,open(fn,'w'),ensure_ascii=False,indent=1)
