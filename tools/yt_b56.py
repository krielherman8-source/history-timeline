import re,json,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor

OK=['PBS Eons','SciShow','Veritasium','Kurzgesagt','Crash Course','CrashCourse','BBC','National Geographic','PBS Space Time','Smithsonian','The British Museum','Royal Institution','NOVA PBS Official','Stated Clearly','Natural History Museum','History Time','TED-Ed','Ted-Ed','Sabine Hossenfelder','World History Encyclopedia','Science Magazine','Nature Video','UNESCO','The Met','Getty Museum','PBS NewsHour','DW Documentary','DW News','Al Jazeera English','NASA','NASA Goddard','European Space Agency, ESA','MinuteEarth','Smarthistory','Khan Academy','Scientific American','Vox','Insider','The Guardian','The New York Times','Washington Post','Associated Press','Reuters','CBC News','ABC News In-depth','ABC Australia','PBS','Penn Museum','Stanford','University of Oxford','Cambridge University','Numberphile','HISTORY','Atlas Obscura','Great Big Story','Tom Scott','Fall of Civilizations','CERN','ESO','European Southern Observatory','Fermilab','Anton Petrov','Dr. Becky','Stefan Milo','Miniminuteman','Toldinstone','Invicta','Kings and Generals','Overly Sarcastic Productions']

Q={
 "huronian-glaciation": "Huronian glaciation snowball Earth Great Oxidation",
 "great-unconformity": "Great Unconformity Grand Canyon missing billion years",
 "chengjiang-biota": "Chengjiang biota Cambrian fossils Yunnan",
 "karoo-supergroup": "Karoo fossils therapsids Permian South Africa",
 "riversleigh-fossils": "Riversleigh fossils Queensland Australia",
 "swartkrans": "Swartkrans Bob Brain hunters or hunted",
 "yana-rhs": "Yana rhinoceros horn site Arctic Siberia ancient humans",
 "folsom-tradition": "Folsom George McJunkin ancient Americans",
 "afanasievo-culture": "Afanasievo culture Altai Siberia herders",
 "toprak-kala": "Toprak Kala Khorezm Uzbekistan fortress",
 "tonina-maya": "Tonina Maya Chiapas",
 "alodia-nubia": "Alodia Alwa Christian Nubia Soba Sudan",
 "tadmekka": "Tadmekka Mali medieval trans-Saharan trade",
 "sofala": "Sofala Mozambique Swahili gold trade",
 "khara-khoto": "Khara-Khoto Black City Tangut Western Xia",
 "burana-balasagun": "Burana Tower Balasagun Kyrgyzstan",
 "wairau-bar": "Wairau Bar early Maori New Zealand",
 "ollantaytambo": "Ollantaytambo Inca Peru",
 "nzambi-ampungu": "Kongo creation mythology Nzambi",
 "mawu-lisa": "Mawu-Lisa Dahomey Vodun creation",
 "bachue-muisca": "Bachue Muisca myth Colombia",
 "xipe-totec": "Xipe Totec Aztec",
 "boitata": "Boitata Brazilian folklore",
 "iktomi-lakota": "Iktomi Lakota spider trickster",
 "mimi-spirits": "Mimi spirits Arnhem Land rock art",
 "alpamysh": "Alpamysh Uzbek epic",
 "yuki-onna": "Yuki-onna Japanese snow woman",
 "hinemoa": "Hinemoa Tutanekai Rotorua",
 "zealandia": "Zealandia eighth continent New Zealand",
 "shaanxi-earthquake-1556": "1556 Shaanxi earthquake deadliest China",
 "pre-adamite-hypothesis": "pre-Adamites Isaac La Peyrere",
 "bonilla-observation-1883": "Bonilla 1883 objects crossing sun Mexico",
 "nebraska-man": "Nebraska Man fossil tooth",
 "trunko-1924": "Trunko globster South Africa",
 "beardmore-relics": "Beardmore relics Viking Ontario",
 "aztec-saucer-hoax-1948": "Aztec New Mexico crashed saucer hoax Frank Scully",
 "ancash-earthquake-1970": "1970 Ancash earthquake Yungay Peru",
 "banqiao-dam-1975": "Banqiao Dam failure 1975 China",
 "brazil-ufo-night-1986": "1986 Brazil night of the UFOs"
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
json.dump(candidates,open('videos_b56_candidates.json','w'),ensure_ascii=False,indent=1)
print('Total entries with candidate hits:', sum(1 for v in candidates.values() if v))
