# Batch 59 (2027-01-01): new entries across deep time, world societies, myths, catastrophes, hoaxes and anomalies
H,M='history','myth'
def X(id,title,lane,status,pr,start,ev,main,alts,src,img=None,end=None,changed=None,dateNote=None,statusNote=None):
  d=dict(id=id,title=title,lane=lane,status=status,priority=pr,start=start,end=end,ev=ev,main=main,alts=alts,src=src,img=img)
  if changed:d['changed']=changed
  if dateNote:d['dateNote']=dateNote
  if statusNote:d['statusNote']=statusNote
  return d
E=[]

# --- part 1: Deep time, early humans & prehistoric worlds ---

# --- part 1: Deep time, early humans & prehistoric worlds ---
E+=[
X('isua-greenstone-belt', 'Isua Greenstone Belt: Greenland rocks nearly four billion years old and the debate over earliest life', 'history', 'confirmed', 3, -3800000000, ['geological', 'radiometric', 'isotopic'],
 'The Isua Greenstone Belt in southwestern Greenland contains metamorphosed volcanic and sedimentary rocks about 3.7 to 3.8 billion years old. Pillow lavas indicate that some of the lavas erupted underwater. The belt is a major focus of research into the emergence of life and the tectonic processes of the early Earth.',
 [('Biological traces', 'In 1996, light carbon isotopes from the region were proposed as evidence of biological activity. In 2016, researchers described layered structures about 3.7 billion years old as stromatolites built by microbial communities.'), ('Non-biological explanations', 'Other geologists interpret the proposed stromatolites as products of deformation and alteration. Similar structures can form through non-biological processes, and the question remains under investigation.'), ('Rival tectonic models', 'Some researchers interpret the belt as a product of plate tectonics resembling modern processes; others propose different regimes involving mantle plumes or heat-pipe tectonics.')],
 ['wiki:Isua_Greenstone_Belt'], img='File:Li 2.jpg', end=-3700000000, dateNote='c. 3.8–3.7 billion years ago', statusNote='Age of the rocks is established; proposed traces of life are disputed'),

X('mistaken-point', 'Mistaken Point: some of the oldest known assemblages of large organisms, preserved on Newfoundland cliffs', 'history', 'confirmed', 3, -580000000, ['palaeontological', 'geological'],
 "Mistaken Point, on Newfoundland's Avalon Peninsula, preserves Ediacaran fossils in rocks of deep marine origin dated to about 580–560 million years ago. UNESCO describes them as the oldest known assemblages of large fossils anywhere. Shiva Balak Misra discovered the first of the fossils in 1967, and the site became a World Heritage Site in 2016.",
 [('Early animals', 'The International Union of Geological Sciences describes the site as an example of where life first became large and metazoan communities bloomed.'), ('Climate and diversification', 'One proposal links a rapid diversification of Ediacaran organisms, called the Avalon explosion, to the warming and oxygenation that followed earlier glaciations.')],
 ['wiki:Mistaken_Point_Ecological_Reserve', 'url:https://whc.unesco.org/en/list/1497|Mistaken Point - UNESCO World Heritage Centre|heritage', 'wiki:Ediacaran_biota'], img='File:Ediacaran_fossils_Mistaken_Point_Newfoundland.jpg', end=-560000000, dateNote='c. 580–560 million years ago'),

X('cerro-ballena', 'Cerro Ballena: repeated Miocene mass deaths of whales in Chile’s Atacama Desert', 'history', 'confirmed', 3, -9000000, ['palaeontological', 'geological'],
 'Cerro Ballena, or Whale Hill, near Caldera in northern Chile, contains more than 40 fossil whale and dolphin skeletons, together with seals, fish and aquatic sloths. Whale fossils were noticed there in 1965, and highway expansion led to major excavations and Smithsonian-supported study in the early 2010s. The remains occur in four fossil levels dated by associated fossils to the Late Miocene.',
 [('Toxic algal blooms', 'Researchers attribute most of the deaths to toxins released during harmful algal blooms, possibly promoted by high levels of iron. Carcasses would then have been carried by waves onto a flat coastal area.'), ('Other causes of stranding', 'The researchers noted that many causes can produce whale strandings, while favouring algal toxins for this site.')],
 ['wiki:Cerro_Ballena'], img='File:Adult_and_juvenile_fossil_rorqual_skeletons_from_Cerro_Ballena_-_Proc_R_Soc_B_281_20133316_4_c.jpg', end=-6450000, dateNote='c. 9.03–6.45 million years ago'),

X('tautavel-man', 'Tautavel Man: Middle Pleistocene humans from the Arago cave in southern France', 'history', 'confirmed', 3, -550000, ['archaeological', 'palaeontological'],
 'The Caune de l’Arago cave at Tautavel, France, preserves remains of archaic humans who lived there roughly 550,000 to 400,000 years ago. The reconstructed skull, based on specimens known as Arago 21 and Arago 47, has an estimated brain capacity of 1,166 cubic centimetres.',
 [('Homo heidelbergensis', 'Many researchers group these Europeans with populations that eventually gave rise to the Neanderthals, and some assign the Tautavel remains to Homo heidelbergensis.'), ('European Homo erectus', 'Other classifications place them within Homo erectus as a European subspecies, Homo erectus tautavelensis; aspects of the skull resemble typical Homo erectus.')],
 ['wiki:Tautavel_Man'], img='File:Homme_de_Tautavel.jpg', end=-400000, dateNote='c. 550,000–400,000 years ago'),

X('shulgan-tash-cave', 'Shulgan-Tash Cave: Ice Age paintings in the southern Urals', 'history', 'confirmed', 3, -34400, ['archaeological', 'rock art', 'radiometric', 'radiocarbon'],
 'Shulgan-Tash, also called Kapova Cave, in Bashkortostan, Russia, contains more than 190 Upper Palaeolithic images, including mammoths, horses, rhinoceroses, bison and a camel, many deep inside the cave. Calcite beneath and above the paintings brackets them broadly between about 36,400 and 14,500 years ago, while radiocarbon dates from cultural layers suggest about 19,600–16,300 years ago. Alexander Ryumin discovered the paintings in 1959; they were inscribed by UNESCO in 2025.',
 [('Challenging a regional theory of cave art', 'Before the discovery, Palaeolithic cave painting was widely thought to be exclusive to France and Spain. The Ural paintings extended its known distribution far to the east.'), ('Different bases for dating', 'The broader and narrower age estimates come from different materials: mineral layers enclosing the paintings and cultural deposits on the cave floor, respectively.')],
 ['wiki:Shulgan-Tash_Cave', 'url:https://whc.unesco.org/en/list/1743|Rock Paintings of Shulgan-Tash Cave - UNESCO World Heritage Centre|heritage'], img='File:Kapova cave, replica.JPG', end=-12500, dateNote='Upper Palaeolithic; bracketing range c. 36,400–14,500 years ago'),

X('taima-taima', 'Taima-Taima: early hunters and extinct megafauna in Venezuela', 'history', 'confirmed', 3, -12200, ['archaeological', 'palaeontological', 'radiocarbon'],
 'Taima-Taima in Falcón, Venezuela, was investigated from 1964 by José Cruxent and other researchers. Its earliest occupation has been dated to about 14,200–12,980 years ago. Finds include a projectile point lodged in the pelvis of an extinct proboscidean and remains of other extinct mammals, as well as El Jobo spear points.',
 [('Pre-Clovis South America', 'The site has been cited as evidence that people reached South America earlier than the Clovis culture of North America, challenging models that placed the first widespread settlement of the Americas with Clovis.'), ('Earlier El Jobo chronology', 'Cruxent also discovered El Jobo projectile points at the site, believed to be among the earliest such artefacts in South America and estimated to go back to about 16,000 years ago, earlier than the date given for the occupation layers.')],
 ['wiki:Taima-Taima'], img='File:Petroglifo_en_taimataima.jpg', end=-11000, dateNote='c. 14,200–12,980 years ago'),

X('lapa-do-santo', 'Lapa do Santo: elaborate early Holocene funerary rituals in Brazil', 'history', 'confirmed', 3, -8500, ['archaeological', 'radiocarbon', 'genetic'],
 'Lapa do Santo, a rock shelter in the Lagoa Santa region of Minas Gerais, Brazil, records hunter-gatherer occupation from about 8500 BCE onward. Burials began around 10,600–10,300 years ago. Between about 9,600 and 9,400 years ago, some bodies were defleshed, altered and burned before reburial, including an early American case of decapitation.',
 [('Funerary ritual', 'Archaeologists interpret these treatments as structured rites that reduced the body before reburial, in communities that left no monumental architecture or grave goods.'), ('Possible cannibalism', 'Cut and defleshed bones with traces of burning suggest that some of the practices may have involved cannibalism, which remains uncertain.'), ('Cranial form and genetic ancestry', 'The skulls have a Palaeoamerican form shared with other Lagoa Santa groups. Genomic analysis found the individuals to be related exclusively to other Native Americans.')],
 ['wiki:Lapa_do_Santo'], img='File:Lapa_do_Santo_-_Overview_mais_esqueleto_para_apresentar.jpg', dateNote='From c. 8500 BCE; three occupation phases through the Holocene'),

X('nemrik-9', 'Nemrik 9: an early village on the Tigris before pottery', 'history', 'confirmed', 3, -9800, ['archaeological', 'radiocarbon', 'genetic'],
 'Nemrik 9, in present-day northern Iraq, was a Pre-Pottery Neolithic A settlement occupied about 9800–8270 BCE. Polish archaeologists excavated it between 1985 and 1989 as part of a salvage project ahead of dam construction. The site had rounded mudbrick buildings, communal courtyards, graves, grinding stones and stone and clay art objects, including a series of sixteen bird heads.',
 [('Hunting and early domestication', 'Most animal remains are from wild species, with relatively few bones attributed to domestic animals. Plant remains included bitter vetch, peas and lentils, for which it was not determined whether they were domesticated.'), ('Art and symbolic life', 'The bird heads and other figures document artistic production, but their specific meanings are not recorded.')],
 ['wiki:Nemrik_9'], img='File:Pierres sculptées de nemrik.png', end=-8270, dateNote='c. 9800–8270 BCE'),

X('tambun-rock-art', 'Tambun rock art: prehistoric paintings on a limestone hill in Malaysia', 'history', 'confirmed', 3, -10000, ['archaeological', 'rock art'],
 'The Tambun rock paintings are on the western face of Gunung Panjang, near Ipoh in Perak, Malaysia. They were discovered in 1959 by R. L. Rawlings of the Gurkha Rifles. Probably painted with haematite, they have been estimated to be between 12,000 and 2,000 years old.',
 [('Orang Asli ancestry', 'The paintings have been suggested to be the work of ancestors of the Orang Asli and to have had spiritual importance.'), ('Uncertain dating', 'No narrow date has been established for the paintings; the published estimate spans ten thousand years.')],
 ['wiki:Tambun_rock_art'], img='File:Tambun_Cave_Art.jpg', end=1, dateNote='Estimated c. 12,000–2,000 years ago'),

X('tadrart-acacus', 'Tadrart Acacus: Saharan rock art recording a greener Libya', 'history', 'confirmed', 3, -12000, ['archaeological', 'rock art', 'radiocarbon'],
 'The Acacus Mountains of southwestern Libya preserve paintings and carvings dated from about 12,000 BCE to 100 CE. They depict giraffes, elephants, ostriches, camels, horses and people dancing and making music. Archaeological deposits document shifts between mobile foraging, intensive processing of wild grains and pastoralism as the climate changed. UNESCO listed the area in 1985.',
 [('Early dairy use', 'Ceramic residues from Tadrart Acacus contain processed milk lipids dated to about 7,500 years ago, early evidence of dairying in the region.'), ('Adaptation to climate', 'Archaeologists relate changes in mobility and food processing to alternating humid and dry periods during the Holocene.')],
 ['wiki:Acacus_Mountains', 'url:https://whc.unesco.org/en/list/287|Rock-Art Sites of Tadrart Acacus - UNESCO World Heritage Centre|heritage'], img='File:Tadrart_Acacus_1.jpg', end=100, dateNote='Rock art c. 12,000 BCE–100 CE'),

]
