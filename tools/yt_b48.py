import re,json,urllib.request,urllib.parse
OK=['RNZ', '1News', 'TVNZ', 'France 24 English', 'CNA', 'CNA Insider', 'South China Morning Post', 'The Guardian', 'euronews', 'Parks Canada', 'Canadian Museum of History', 'AFP News Agency', 'Atlas Obscura', 'Great Big Story', 'Tom Scott', 'The New York Times', 'Washington Post', 'The Wall Street Journal', 'Sky News', 'Field Museum', 'Royal Ontario Museum', 'Te Ara', 'Auckland Museum', 'Museum of New Zealand', 'UNESCO', 'Geo History', 'Wion', 'Channel 4 News', 'ITV News', 'Insider','Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'madinat-al-zahra': 'Medina Azahara caliphate city Cordoba', 'ziryab-blackbird': 'Ziryab Cordoba musician', 'roderic-la-cava-locked-house': 'Visigoths last king Roderic 711', 'covadonga-722': 'Covadonga Pelayo', 'martyrs-of-cordoba': 'Martyrs of Cordoba', 'fatima-al-fihri-qarawiyyin': 'al-Qarawiyyin oldest university Fez', 'ibn-tumart-mahdi': 'Almohads history', 'volubilis-idris': 'Volubilis Morocco Roman ruins', 'moors-last-sigh-1492': 'fall of Granada 1492', 'sacromonte-lead-books': 'Lead Books of Sacromonte', 'spanish-inquisition-black-legend': 'Spanish Inquisition history', 'sebastianism': 'King Sebastian Portugal Alcacer Quibir', 'antillia-seven-cities': 'Antillia phantom island', 'zohar-authorship': 'Zohar Kabbalah history', 'numantia-133-bce': 'Numantia siege', 'viriathus': 'Viriathus Lusitanians Rome', 'gadir-temple-of-melqart': 'Cadiz Phoenician Gadir', 'aphrodite-paphos': 'Aphrodite rock Cyprus Paphos sanctuary', 'crete-365-tsunami': '365 AD Crete earthquake tsunami', 'naghol-land-diving': 'Pentecost land diving Vanuatu', 'thomas-baker-fiji-1867': 'Fiji missionary eaten apology Thomas Baker', 'michael-rockefeller-1961': 'Michael Rockefeller disappearance Asmat', 'funafuti-darwins-drill': 'Darwin coral atoll formation theory', 'nauru-phosphate': 'Nauru phosphate mining history', 'mabo-1992': 'Eddie Mabo native title', 'tintagel-artognou': 'Tintagel excavation Dark Age palace', 'merlin': 'Merlin legend origins Myrddin', 'khirokitia': 'Khirokitia Neolithic Cyprus', 'boxgrove-man': 'Boxgrove Man', 'nesher-ramla-homo': 'Nesher Ramla Homo', 'solo-man-ngandong': 'Homo erectus last Ngandong Java', 'denny-hybrid': 'Denny Neanderthal Denisovan hybrid', 'ust-ishim-man': 'Ust-Ishim genome 45000', 'berwyn-1974': 'Berwyn Mountain UFO 1974', 'paul-is-dead-1969': 'Paul is dead rumour Beatles', 'rosicrucian-manifestos-1614': 'Rosicrucians history', 'ireland-shakespeare-forgeries': 'William Henry Ireland Shakespeare forgeries', 'entombed-toads': 'toad in stone mystery'}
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
fn=sys.argv[2] if len(sys.argv)>2 else 'videos_b48_candidates.json'
candidates={}
with ThreadPoolExecutor(8) as ex:
  for k,hits,err in ex.map(one,Q.items()):
    if hits is None: print(k,err,flush=True); continue
    candidates[k]=hits
    print(k,'->',[(h['channel'],h['title'][:70]) for h in hits[:3]] or 'NONE',flush=True)
json.dump(candidates,open(fn,'w'),ensure_ascii=False,indent=1)
