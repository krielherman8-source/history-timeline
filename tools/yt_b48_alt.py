import re,json,urllib.request,urllib.parse
OK=['RNZ', '1News', 'TVNZ', 'France 24 English', 'CNA', 'CNA Insider', 'South China Morning Post', 'The Guardian', 'euronews', 'Parks Canada', 'Canadian Museum of History', 'AFP News Agency', 'Atlas Obscura', 'Great Big Story', 'Tom Scott', 'The New York Times', 'Washington Post', 'The Wall Street Journal', 'Sky News', 'Field Museum', 'Royal Ontario Museum', 'Te Ara', 'Auckland Museum', 'Museum of New Zealand', 'UNESCO', 'Geo History', 'Wion', 'Channel 4 News', 'ITV News', 'Insider','Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'madinat-al-zahra': 'Madinat al-Zahra', 'ziryab-blackbird': 'Ziryab', 'covadonga-722': 'Battle of Covadonga', 'ibn-tumart-mahdi': 'Almohad Caliphate', 'volubilis-idris': 'Volubilis', 'moors-last-sigh-1492': 'Alhambra Granada history', 'sebastianism': 'Sebastianism Portugal', 'zohar-authorship': 'Kabbalah Zohar', 'numantia-133-bce': 'Numantia', 'gadir-temple-of-melqart': 'Cadiz oldest city Europe', 'aphrodite-paphos': 'Paphos Cyprus archaeology', 'crete-365-tsunami': 'ancient tsunami Alexandria 365', 'thomas-baker-fiji-1867': 'Fiji cannibal curse apology 2003', 'michael-rockefeller-1961': 'Michael Rockefeller New Guinea', 'funafuti-darwins-drill': 'how atolls form', 'merlin': 'Merlin history', 'khirokitia': 'Choirokoitia', 'solo-man-ngandong': 'Homo erectus Java last', 'denny-hybrid': 'Neanderthal Denisovan daughter', 'ust-ishim-man': 'oldest modern human genome Siberia', 'nesher-ramla-homo': 'Israel fossil new human lineage 2021', 'berwyn-1974': 'Welsh Roswell Berwyn', 'paul-is-dead-1969': 'Paul McCartney dead conspiracy', 'rosicrucian-manifestos-1614': 'Rosicrucian', 'ireland-shakespeare-forgeries': 'Shakespeare forgery Ireland 1796', 'entombed-toads': 'toads found alive in rock', 'martyrs-of-cordoba': 'Cordoba mosque cathedral history', 'sacromonte-lead-books': 'Sacromonte Granada', 'viriathus': 'Viriato', 'antillia-seven-cities': 'phantom islands maps'}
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
fn=sys.argv[2] if len(sys.argv)>2 else 'videos_b48alt_candidates.json'
candidates={}
with ThreadPoolExecutor(8) as ex:
  for k,hits,err in ex.map(one,Q.items()):
    if hits is None: print(k,err,flush=True); continue
    candidates[k]=hits
    print(k,'->',[(h['channel'],h['title'][:70]) for h in hits[:3]] or 'NONE',flush=True)
json.dump(candidates,open(fn,'w'),ensure_ascii=False,indent=1)
