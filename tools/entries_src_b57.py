# Batch 57 (2026-12-30): Deep time, early humans & prehistoric worlds; ancient & medieval societies
# across under-covered regions; world myths & folklore; catastrophes, hoaxes, anomalies & UFO reports.
H,M='history','myth'
def X(id,title,lane,status,pr,start,ev,main,alts,src,img=None,end=None,changed=None,dateNote=None,statusNote=None):
  d=dict(id=id,title=title,lane=lane,status=status,priority=pr,start=start,end=end,ev=ev,main=main,alts=alts,src=src,img=img)
  if changed:d['changed']=changed
  if dateNote:d['dateNote']=dateNote
  if statusNote:d['statusNote']=statusNote
  return d
E=[]

# --- part 1: Deep time, early humans & prehistoric worlds ---
E+=[
X('sudbury-impact','Sudbury Basin: a 1.85-billion-year-old impact crater beneath Ontario mining country',H,'confirmed',3,-1849000000,['geological','geochemical','textual'],
 "The Sudbury Basin in Ontario, Canada, is the eroded remnant of an impact crater formed about 1.849 billion years ago. The original crater is estimated to have been around 130 km across, and debris from the impact has been found as far away as Minnesota. The area is rich in nickel and copper ores; blasting during construction of the Canadian Pacific Railway exposed a large concentration of ore in 1883, leading to a mining settlement.",
 [('Terrestrial igneous origin','Earlier geological interpretations considered ordinary volcanic or igneous processes, a question complicated by volcanic activity in the region at around the same time. Reports in the late 1960s of shatter cones and shock-deformed quartz helped establish a consensus on an impact origin by about 1970.'),
  ('Asteroid or comet','Geochemical studies have suggested either a chondritic asteroid or a comet. A 2014 analysis argued that a comet was more likely; the identity of the impactor remains debated.')],
 ['wiki:Sudbury_Basin','doi:10.1111/ter.12125'],img='Sudbury_Basin',dateNote='c. 1.849 billion years ago (Paleoproterozoic)',changed="Geologists reached a broad consensus around 1970 that the basin, long known for its mineral deposits, was formed by a cosmic impact."),

X('doushantuo-microfossils','Doushantuo Formation: microscopic fossils from Ediacaran China and the debate over the first animal embryos',H,'confirmed',3,-635000000,['geological','palaeontological'],
 "The Doushantuo Formation of southern China spans roughly 635 to 551 million years ago, the time after the Cryogenian glaciations. At sites such as Weng'an in Guizhou, phosphate preserved microorganisms in cellular detail. Among the finds are spherical fossils that some researchers interpret as early animal eggs and embryos, together with algae and other microorganisms.",
 [('Early animal embryos','One interpretation identifies many of these fossils as eggs and embryos of early animals, possibly sponges or cnidarians, extending the history of animals well before the Cambrian.'),
  ('Algae, bacteria or minerals','Other researchers have proposed that some of these structures were spores or algal cells, giant sulphur bacteria, or, in the case of Vernanimalcula, products of non-biological mineral processes. The scarcity of corresponding adult forms is one reason the question remains open.')],
 ['wiki:Doushantuo_Formation','doi:10.1038/315655a0'],img='File:Chuaria Doushantuo Ancanping assemblage.png',end=-551000000,dateNote='c. 635–551 million years ago (Ediacaran)',statusNote='Fossils confirmed; identity of some forms disputed'),

X('rhynie-chert','Rhynie chert: a Scottish hot-spring ecosystem that preserved early life on land down to the cell',H,'confirmed',3,-410000000,['geological','palaeontological'],
 "Near Rhynie in Aberdeenshire, Scotland, silica-rich water from hot springs preserved an early land ecosystem about 410 million years ago. William Mackie discovered the chert while mapping the area in 1910–1913. It contains simple leafless plants, fungi, algae and arthropods, often with individual cell walls still visible, and records interactions such as parasitism and plant–fungal partnerships.",
 [('Classification of Prototaxites','The largest organism at Rhynie was Prototaxites, which grew a metre or more above the surrounding community. It was long interpreted as a fungus; a 2026 study proposed instead that it belonged to an extinct lineage of eukaryotes.'),
  ('A single snapshot or repeated episodes','The fossils are sometimes described as a snapshot of an early ecosystem. The site actually consists of numerous beds formed during repeated episodes of spring activity, preserving a succession of related communities.')],
 ['wiki:Rhynie_chert','doi:10.1017/S0016756819000670'],img='Rhynie_chert',dateNote='c. 410 million years ago (Early Devonian)'),

X('jehol-biota','Jehol Biota: feathered dinosaurs, early birds and flowering plants buried by volcanic ash in Cretaceous China',H,'confirmed',3,-135000000,['geological','palaeontological'],
 "The Jehol Biota refers to the Early Cretaceous ecosystem of northeastern China and nearby Korea, dated to about 135–121 million years ago. Lakes and wetlands were repeatedly covered by volcanic ash, which preserved articulated animals and plants, including soft tissues, feathers and stomach contents. The fossils include feathered dinosaurs, many birds, early mammals and some of the earliest known flowering plants.",
 [('Boundaries and age of the biota','Researchers have defined the Jehol Biota in different ways since Amadeus William Grabau described the Jehol fauna in 1923, and different research teams have disputed the ages of its layers and which formations belong to it.'),
  ('How the fossils were preserved','Some discussions of such deposits consider large floods. Geological descriptions of the Jehol layers note the absence of damage typical of large floods and attribute preservation to repeated volcanic ashfalls that quickly buried organisms in and around lakes.')],
 ['wiki:Jehol_Biota','wiki:Sinosauropteryx'],img='Sinosauropteryx',end=-121000000,dateNote='c. 135–121 million years ago (Early Cretaceous)'),

X('wadi-al-hitan','Wadi Al-Hitan: Egypt\'s Valley of the Whales, where early whales with tiny hind legs lie fossilised',H,'confirmed',3,-41000000,['geological','palaeontological'],
 "Wādī al-Ḥītān, or the Valley of the Whales, lies in the desert of Faiyum Governorate, about 150 km southwest of Cairo. Its Middle to Late Eocene rocks contain hundreds of fossils of early whales, as well as sea cows, sharks and other marine animals. The first whale skeletons were found in the winter of 1902–03. Some of the large Basilosaurus skeletons retain small hind legs, feet and toes. UNESCO inscribed the site in 2005.",
 [('Land mammals returning to the sea','Palaeontologists regard these fossils as documenting the transition of whales from land-dwelling mammals to fully marine animals; the small hind limbs are interpreted as remnants of that ancestry.'),
  ('A former sea','The marine fossils show that this now arid valley was once covered by a coastal sea, illustrating how much the geography of northern Africa has changed.')],
 ['wiki:Wadi_al_Hitan','url:https://whc.unesco.org/en/list/1186|UNESCO World Heritage Centre: Wadi Al-Hitan (Whale Valley)|institution'],img='Wadi_al_Hitan',dateNote='Middle to Late Eocene, around 40 million years ago'),

X('yuanmou-man','Yuanmou Man: two fossil teeth and the disputed age of early humans in Yunnan, China',H,'confirmed',3,-1700000,['archaeological','palaeontological','palaeomagnetism'],
 "On 1 May 1965, geologist Qian Fang found two upper incisors of an archaic human in the Yuanmou Basin of Yunnan, southwestern China. They were described in 1973 as Homo erectus. Stone tools have also been recovered from the area. The remains are among the evidence for early hominins in East Asia.",
 [('Different dates','Published age estimates vary widely because faults disrupt the layers. Palaeomagnetic studies in 1976 and 2008 gave about 1.7 million years, other studies gave roughly 1.6–1.1 million years, and one reassessment suggested a much younger age.'),
  ('Possible early fire','Burnt material from the site led to suggestions of very early human use of fire; such burnt remains have also been attributed to natural wildfires.')],
 ['wiki:Yuanmou_Man','doi:10.1006/jhev.2002.0555'],img='Yuanmou_Man',dateNote='possibly c. 1.7 million years ago; age disputed',statusNote='Fossils confirmed; dating disputed'),

X('kapthurin-formation','Kapthurin Formation, Kenya: early stone blades, ochre and the transition to the Middle Stone Age',H,'confirmed',3,-500000,['archaeological','geological','geochronology'],
 "The Kapthurin Formation in Kenya's Rift Valley, near Lakes Baringo and Bogoria, preserves stone tools and animal bones between layers of volcanic ash that allow argon–argon dating. It contains evidence of blade production around 500,000 years ago. Later layers show older Acheulean handaxe technology alongside Middle Stone Age prepared-core techniques, and ochre fragments at least about 285,000 years old.",
 [('A gradual transition','Because the two kinds of tools occur together in some sediments, archaeologists have interpreted the change from Acheulean to Middle Stone Age technology as gradual rather than abrupt. Differences between nearby sites also suggest regional variation.'),
  ('Environment and change','Some researchers have linked changes in technology to environmental changes around former freshwater springs; the strength of that connection is uncertain.'),
  ('Uses of ochre','The ochre may have been used as body adornment, but its original purpose is not directly known.')],
 ['wiki:Kapthurin_Formation','doi:10.1006/jhev.2001.0513'],img='Kapthurin_Formation',end=-280000,dateNote='c. 500,000–280,000 years ago (Middle Pleistocene)'),

X('minatogawa-people','Minatogawa remains: Ice Age people found in a limestone fissure on Okinawa',H,'confirmed',3,-22000,['archaeological','genetic'],
 "In a limestone quarry in southern Okinawa, human remains were found in a narrow rock fissure along with deer and boar bones. Local resident Seiho Oyama noticed fossil fragments in purchased building stone, and excavations led by Hisashi Suzuki began in 1968. The people, generally dated to around 20,000–22,000 BCE, are among the oldest human remains known from the Japanese archipelago.",
 [('Violence and cannibalism','Suzuki suggested that the individuals had been killed and cannibalised and their remains thrown into the fissure. This interpretation rests on broken and scattered bones and damage to one skull, and is not the only conceivable explanation for how remains accumulated in a fissure.'),
  ('Ancestry','Earlier comparisons of bone shape suggested the Minatogawa people were distant from later Jōmon and modern Japanese populations. More recent DNA analysis found genetic links with East Asian populations, including Jōmon people, without identifying them as direct ancestors.')],
 ['wiki:Minatogawa_Man','doi:10.1086/694447'],img='Minatogawa_Man',end=-20000,dateNote='c. 22,000–20,000 BCE'),

X('burzahom','Burzahom: Neolithic pit dwellings and megaliths in the Kashmir Valley',H,'confirmed',3,-3000,['archaeological','textual'],
 "Burzahom, in the Kashmir Valley, is a prehistoric settlement with four main phases between about 3000 and 1000 BCE. The earliest inhabitants lived in circular or oval pits dug into the ground and used bone and stone tools; they hunted and gathered and practised early cultivation. Later phases brought structures at ground level, wheel-made pottery and large standing menhirs. Finds indicate contacts with Central Asia, Southwest Asia and the plains of India.",
 [('Connections with other regions','Burials and tools at Burzahom have been compared with those of Neolithic northern China, while its pottery resembles pottery from the Swat valley in present-day Pakistan. The pottery itself differs from Chinese Neolithic pottery, leaving open how far the various similarities reflect migration, exchange or local development.'),
  ('Burials and beliefs','Human skeletons were buried in a seated position, sometimes together with dogs or deer. Some skulls bear marks interpreted as trepanation. The rituals and beliefs behind these practices are known only indirectly from the archaeological remains.')],
 ['wiki:Burzahom_archaeological_site','url:https://whc.unesco.org/en/tentativelists/5917/|UNESCO World Heritage Centre: Burzahom tentative list|institution'],img='Burzahom_archaeological_site',end=-1000,dateNote='c. 3000–1000 BCE'),

X('pedra-pintada','Caverna da Pedra Pintada: early Amazonian foragers and rock art in northern Brazil',H,'confirmed',3,-9200,['archaeological','radiocarbon'],
 "Caverna da Pedra Pintada, near Monte Alegre in Pará, Brazil, preserves evidence of human visits from about 11,200 years ago. Excavations by Anna C. Roosevelt between 1990 and 1992 recovered stone tools and the remains of fruits, seeds, fish, birds and other animals, indicating a broad diet in a humid tropical environment. The cave also contains paintings, including hand stencils, geometric designs and human figures.",
 [('Routes into South America','Some earlier models held that the Amazon was settled later than the Andes and that settlement followed migration from North America through the highlands. Roosevelt argued that Pedra Pintada shows a distinct, early population adapted to Amazonian environments.'),
  ('Independence from North American hunters','Roosevelt further suggested that North American big-game hunters were not the sole source of migration into South America. The extent to which these Amazonian groups represent a separate migration remains a question for research.')],
 ['wiki:Caverna_da_Pedra_Pintada'],img='File:Pedra pintada frente.jpg',end=-8000,dateNote='earliest occupation c. 11,200–10,000 years ago',changed="Its publication in the 1990s challenged the view that Amazonian settlement began later than settlement of the Andes."),
]
