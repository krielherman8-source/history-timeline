import re,json,urllib.request,urllib.parse
OK=['RNZ', '1News', 'TVNZ', 'France 24 English', 'CNA', 'CNA Insider', 'South China Morning Post', 'The Guardian', 'euronews', 'Parks Canada', 'Canadian Museum of History', 'AFP News Agency', 'Atlas Obscura', 'Great Big Story', 'Tom Scott', 'The New York Times', 'Washington Post', 'The Wall Street Journal', 'Sky News', 'Field Museum', 'Royal Ontario Museum', 'Te Ara', 'Auckland Museum', 'Museum of New Zealand', 'UNESCO', 'Geo History', 'Wion', 'Channel 4 News', 'ITV News', 'Insider','Vox','DW News','Radio Free Europe/Radio Liberty','The Royal Society','Royal Society of Chemistry','Science History Institute','Lyme Regis Museum','Arirang TV','KBS WORLD TV','Asian Civilisations Museum','Natural History Museum of Denmark','National Museum of Denmark','The Economist','NBC News','CBS News','Associated Press','Reuters','Fall of Civilizations','SciShow','Veritasium','Smarthistory','Khan Academy','Natural History Museum of Los Angeles County','Scientific American','PBS NewsHour','DW Documentary','Al Jazeera English','Museum of New Zealand Te Papa Tongarewa','NASA','NASA Goddard','European Space Agency, ESA','Royal Museums Greenwich','MinuteEarth','PBS Eons','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','Ted-Ed','TED-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','NHK WORLD-JAPAN','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','INAH TV','Stanford','University of Oxford','Cambridge University','Numberphile']
Q={'kasubi-tombs': 'Kasubi Tombs Uganda', 'nyabinghi': 'Nyabinghi drumming Rastafari', 'luba-lukasa': 'lukasa Luba memory board', 'nkondi-power-figures': 'nkisi nkondi power figure', 'bwiti-iboga': 'Bwiti iboga Gabon', 'najran-ditch-523': 'Najran martyrs Dhu Nuwas', 'dadan-lihyan': 'Dadan AlUla Lihyan', 'qaryat-al-faw': 'Qaryat al-Faw', 'desert-kites': 'desert kites archaeology', 'holy-crown-hungary': 'Holy Crown of Hungary', 'friar-julian-1235': 'Friar Julian Magna Hungaria', 'mari-sacred-groves': 'Mari sacred groves pagan', 'keoua-kilauea-1790': 'Kilauea footprints 1790', 'ai-noa-1819': 'Ai Noa kapu abolition 1819', 'puuhonua-honaunau': 'Puuhonua o Honaunau', 'nafanua': 'Nafanua Samoa goddess', 'taotao-mona': 'taotao mona Guam', 'thanh-giong': 'Giong festival Thanh Giong', 'emerald-buddha': 'Emerald Buddha Wat Phra Kaew', 'ramkhamhaeng-inscription': 'Ram Khamhaeng inscription', 'koh-ker': 'Koh Ker temple Cambodia', 'palmares-zumbi': 'Zumbi dos Palmares quilombo', 'luzia-woman': 'Luzia skull Brazil oldest', 'juazeiro-host-miracle': 'Padre Cicero Juazeiro', 'pedra-da-gavea': 'Pedra da Gavea', 'paraiba-stone-1872': 'Paraiba stone Phoenician', 'ratanaba-2022': 'Ratanaba hoax', 'tayos-metal-library': 'Tayos cave metal library', 'mels-hole': "Mel's Hole bottomless pit", 'mapimi-silent-zone': 'Zone of Silence Mapimi', 'chase-vault': 'Chase Vault Barbados coffins', 'shanti-devi': 'Shanti Devi reincarnation', 'philip-experiment': 'Philip experiment Toronto ghost', 'overtoun-bridge': 'Overtoun Bridge dogs', 'candido-godoi-twins': 'Candido Godoi twins', 'andes-flight-571': 'Andes plane crash 1972 survivors', 'catatumbo-lightning': 'Catatumbo lightning'}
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
fn=sys.argv[2] if len(sys.argv)>2 else 'videos_b50_candidates.json'
candidates={}
with ThreadPoolExecutor(8) as ex:
  for k,hits,err in ex.map(one,Q.items()):
    if hits is None: print(k,err,flush=True); continue
    candidates[k]=hits
    print(k,'->',[(h['channel'],h['title'][:70]) for h in hits[:3]] or 'NONE',flush=True)
json.dump(candidates,open(fn,'w'),ensure_ascii=False,indent=1)
