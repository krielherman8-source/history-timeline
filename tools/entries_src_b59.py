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

# --- part 2: Ancient & medieval worlds ---
E+=[
X('mannaea', 'Mannaea: an Iron Age kingdom south of Lake Urmia between Assyria and Urartu', 'history', 'confirmed', 3, -1000, ['textual', 'archaeological'],
 'Mannaea was a kingdom in northwestern Iran, mainly south and southeast of Lake Urmia, that flourished roughly from the 10th to the 7th century BCE. It had fortified cities and regional governors and shifted between alliances and rivalry with Assyria and Urartu. By the late 7th century BCE it had been absorbed by the Medes.',
 [('Hurro-Urartian connection', 'The Mannaean language is unidentified. Some scholars have proposed a link with the Hurro-Urartian language family.'), ('Other linguistic affiliations', 'Other proposals, drawing in part on genetic evidence from Hasanlu Tepe, suggest ties to Armenian or to a distinct non-Indo-Iranian language.')],
 ['wiki:Mannaea', 'url:https://www.iranicaonline.org/articles/mannea|MANNEA - Encyclopaedia Iranica|web'], img='File:UrmiaM2KP.jpg', end=-600, dateNote='c. 10th–late 7th century BCE'),

X('tuyuhun', 'Tuyuhun: a Xianbei kingdom of Qinghai on the southern Silk Road', 'history', 'confirmed', 3, 284, ['textual'],
 'The Tuyuhun kingdom was established by nomadic peoples related to the Xianbei, traditionally in 284 under Murong Tuyuhun, in what is now Qinghai and Gansu in China. It controlled trade routes between east and west and developed the southern route of the Silk Road. Caught between the Tang and Tibetan empires, it was absorbed by the Tibetan Empire in the mid-7th century.',
 [('Migration narratives and chronology', 'Chinese historical accounts describe a migration led by Murong Tuyuhun from Liaodong toward the west. The recorded dates are not entirely consistent: the kingdom is said to have been established in 284, while his crossing into eastern Qinghai is placed in 307–313.'), ('Divided leadership before the fall', 'In the kingdom’s final period its government split between factions favouring the Tang and factions favouring Tibet, and the latter cooperated with the Tibetan invasion.')],
 ['wiki:Tuyuhun'], img='File:Nirun,_Tuyuhun,_Yueban,_Tuoba_Wei.jpg', end=670, dateNote='284–mid-7th century CE'),

X('sulayhid-dynasty', 'Sulayhid dynasty: Ismaili rulers of Yemen and the reign of Queen Arwa', 'history', 'confirmed', 3, 1047, ['textual'],
 'Ali ibn Muhammad al-Sulayhi founded the Ismaili Sulayhid dynasty in 1047. Aligned with the Fatimid Caliphate in Cairo, it ruled most of Yemen at its height and opposed the Zaydi rulers of the country. In 1086 governance passed to Arwa al-Sulayhi, whose reign lasted until the dynasty ended in 1138.',
 [('Taiyabi and Hafizi allegiances', 'Arwa aligned herself with the Taiyabi Ismaili community, whereas other Ismaili dynasties in Yemen, such as the Zurayids and Hamdanids, followed the Hafizi branch.'), ('Rival religious and political claims', 'The dynasty’s rule formed part of a longer struggle in Yemen between Fatimid-linked Ismailis and the Zaydi Rassids, each asserting religious and political authority.')],
 ['wiki:Sulayhid_dynasty'], img='File:Jibla IMG 5662.JPG', end=1138, dateNote='1047–1138'),

X('kalabhras', 'Kalabhras: poorly documented rulers of the Tamil country between the early dynasties', 'history', 'confirmed', 3, 300, ['textual'],
 'The Kalabhras ruled all or parts of the Tamil region at some time between the 3rd and 6th centuries CE. Their origins and history are uncertain, and much of what is known comes from later inscriptions and literature. Their rule had ended by the last quarter of the 6th century, when the Pallavas and Pandyas consolidated their power.',
 [('A dark age', 'The period is sometimes called a dark age of Tamil history because so few contemporary records survive.'), ('A flourishing literary age', 'In 1922, M. S. Ramaswami Aiyangar called the Kalabhra period the Augustan age of Tamil literature.'), ('Religious patronage', 'Some scholars infer from limited evidence that the Kalabhras supported Jainism and other traditions such as Buddhism, and may have reduced grants to Hindu temples.')],
 ['wiki:Kalabhra_dynasty'], img='File:8th Century Grantha and Vatteluttu Scripts Velvikudi Grant in Sanskrit and Tamil, with labels.jpg', end=575, dateNote='Between the 3rd and late 6th centuries CE', statusNote='Origins, chronology and religious policies remain uncertain'),

X('sultanate-of-sulu', 'Sultanate of Sulu: a maritime Muslim state between the Philippines and Borneo', 'history', 'confirmed', 3, 1405, ['textual', 'oral tradition'],
 'The Sultanate of Sulu was a Sunni Muslim Tausug state in the Sulu Archipelago that at times extended to parts of Mindanao, Palawan and northeastern Borneo. Tradition attributes its foundation to Sharif ul-Hashim, in either 1405 or 1457. Its political sovereignty ended under the 1915 Carpenter Agreement with the United States, after which it continued as a ceremonial institution.',
 [('Two foundation dates', 'Different accounts date the sultanate’s foundation to 1405 and to 1457, both associating it with Sharif ul-Hashim.'), ('Cession or lease of Sabah', 'The English text of an 1878 agreement describes the sultan as ceding northeastern Borneo, while the Malay term has been interpreted by some as meaning a lease. This difference contributed to the North Borneo dispute.')],
 ['wiki:Sultanate_of_Sulu'], img='File:Daru Jambangan.jpg', end=1915, dateNote='1405 or 1457–1915'),

X('sultanate-of-darfur', 'Sultanate of Darfur: the Fur kingdom of western Sudan', 'history', 'confirmed', 3, 1550, ['textual', 'oral tradition'],
 'The Sultanate of Darfur was a state of the Fur people in present-day western Sudan, ruled by the Keira dynasty. In the mid-17th century Sulayman made it an Islamic state. It reached its greatest extent around the late 18th and early 19th centuries, declined and fell in 1874, and was restored by Ali Dinar before the British conquest in 1916.',
 [('Traditional founding story', 'Tradition says that Daali founded the state at Turra by overthrowing the tyrannical Tunjur king Shaw Dorsid. Historians regard the exact timing of the transition from Tunjur to Keira rule as unclear.'), ('Trade, pilgrimage and slavery', 'Darfur lay on pilgrimage routes, and its rulers encouraged religious scholars. Raids ordered by the sultans also supplied enslaved people, who were among the goods exchanged for weapons, horses and cloth.')],
 ['wiki:Sultanate_of_Darfur'], img='File:Darfur Wingate horse.jpg', end=1916, dateNote='c. mid-16th century–1916'),

X('charrua', 'Charrúa: Indigenous nation of Uruguay and neighbouring lands', 'history', 'confirmed', 3, 1515, ['textual', 'oral tradition', 'ethnographic'],
 'The Charrúa are an Indigenous people of present-day Uruguay and adjacent parts of Argentina and Brazil. They were semi-nomadic hunter-gatherers whose movements followed seasonal conditions. The Uruguayan army killed many Charrúa in the 1831 Salsipuedes campaign, and four Charrúa were taken to Paris and exhibited in 1833.',
 [('Colonial accounts', 'Most early written knowledge comes from Spanish observers. The Jesuit Pedro Lozano accused the Charrúa of killing the explorer Juan Díaz de Solís during his 1515 voyage.'), ('Extinction narrative and continuing identity', 'After 1831 the Charrúa were officially described as extinct. Communities survived in neighbouring countries, and contemporary descendants organize to preserve Charrúa memory.')],
 ['wiki:Charrúa'], img='File:Debret2.jpg', dateNote='Documented European contact from 1515; descendants continue to the present'),

X('canari', 'Cañari: an Ecuadorian confederation, its flood tradition and the Inca conquest', 'history', 'confirmed', 3, 1460, ['textual', 'archaeological', 'oral tradition'],
 'The Cañari were an Indigenous confederation of what is now Azuay and Cañar in Ecuador, centred on the area of Tumebamba, present-day Cuenca. After prolonged resistance they were conquered by the Inca under Huayna Capac. In the Inca civil war they supported Huáscar, and later they allied with the Spanish against the Inca. Cañari communities continue in Ecuador.',
 [('Cañari creation tradition', 'Cañari oral tradition tells of a great flood survived by two brothers on a high mountain. One brother married a being with the face of a macaw, and their offspring repopulated the world.'), ('Alliance with the Spanish', 'The Cañari allied with the Spanish against the Inca after having resisted Inca expansion and supported Huáscar in the civil war against Atahualpa.')],
 ['wiki:Cañari'], img='File:Ingapirca Canari storage ruins.jpg', dateNote='Pre-Columbian confederation; known historically especially from the late 15th century to the present', statusNote='Historical people; the creation account is a traditional narrative'),

X('tui-manua', 'Tui Manuʻa: the paramount chiefs of Manuʻa in Samoan oral history', 'history', 'confirmed', 3, 900, ['oral tradition', 'textual'],
 'Tui Manuʻa was the title of the paramount chief of the Manuʻa Islands, now in American Samoa. The title is regarded as the most senior in Samoa. In 1904 the last sovereign holder, Elisala, signed the cession of Manuʻa to the United States, and the title has since remained unoccupied.',
 [('Divine origin', 'Samoan oral histories say that the first Tui Manuʻa was a son of the supreme god Tagaloa and that Manuʻa was the first land created or drawn from the sea.'), ('A widespread maritime confederacy', 'Samoan and Tongan oral traditions describe a wide network under the Tui Manuʻa, extending at times to Tonga, parts of Fiji, Rarotonga and Hawaiʻi. Exchange between western Polynesian societies is well documented; the extent of political control is less certain.')],
 ['wiki:Tui_Manuʻa'], img='File:Elisala.jpg', end=1904, dateNote='Date of origin unknown; traditional accounts precede the expansion of Tonga around 950 CE; sovereignty ended in 1904', statusNote='Chiefdom confirmed; its origins and wider extent derive from oral tradition'),

X('carantania', 'Carantania: an early Slavic principality in the eastern Alps', 'history', 'confirmed', 3, 650, ['textual', 'archaeological'],
 'Carantania was a Slavic principality that emerged in the second half of the 7th century in present-day southern Austria and northeastern Slovenia. Allied with Bavaria against the Avars from the mid-8th century, it became a Frankish vassal and underwent Christianisation led largely by Salzburg. Its internal autonomy ended by 828.',
 [('The Prince’s Stone', 'Carantania is known for an installation ritual in which a free peasant, speaking Slovene at the Prince’s Stone, questioned the new ruler about his integrity and duties. The ceremony continued in later Carinthia.'), ('Origins of the name', 'The name has been traced through Slavic to a pre-Indo-European word associated with rock, or alternatively to a Celtic word meaning friend or ally.')],
 ['wiki:Carantania'], img='File:Carantania 800 AD-en.PNG', end=828, dateNote='Second half of the 7th century–828'),

]

# --- part 3: World myths, sacred traditions & folklore ---
E+=[
X('yucahu', 'Yúcahu: Taíno spirit of cassava and fertility in the Caribbean', 'myth', 'myth-legend', 3, 1490, ['oral tradition', 'textual', 'archaeological'],
 'Yúcahu was the principal deity, or zemi, of the Taíno people of the Caribbean, associated with cassava, agriculture and fertility. His mother Atabey was his feminine counterpart. Because the Taíno had no writing system, the earliest written account comes from the Spanish friar Ramón Pané after European contact.',
 [('Taíno religious tradition', 'Yúcahu was regarded as a benevolent deity of agriculture. Modern neo-Taíno groups include him in adaptations of traditional Taíno religion.'), ('Transmission through colonial accounts', 'Knowledge of Yúcahu depends largely on phonetic spellings recorded by Ramón Pané and Bartolomé de las Casas. The name Bagua, part of his titles, has been translated both as the sea and as master of the sea.')],
 ['wiki:Yúcahu'], img='File:Three-pointed_sculpture_with_carved_face_(zimi),_Taino_Culture,_Puerto_Rico,_c._1000-1494_AD,_stone_-_Fitchburg_Art_Museum_-_DSC08790.JPG', dateNote='Pre-Columbian Taíno tradition; first recorded in writing after European contact in the late 15th century'),

X('waaq', 'Waaq: the sky god of Cushitic-speaking peoples in the Horn of Africa', 'myth', 'myth-legend', 3, 1800, ['oral tradition', 'linguistic', 'textual', 'ethnographic'],
 'Waaq, also Waq or Waaqa, is the name of the sky god in several Cushitic languages. The Oromo still use Waaqa for God, and the word survives in Somali personal and place names, although Somali now mainly uses the Arabic-derived Allaah. The Oromo Irreecha festival is a thanksgiving to Waaqa.',
 [('An independent Cushitic religion', 'Waaq has been described as the god of a pre-Abrahamic Cushitic faith, possibly brought to the Horn of Africa by Proto-Cushitic speakers. In this account it was not derived from later Abrahamic religions.'), ('Religious change and revival', 'Use of the name declined as Christianity and Islam spread. Since the later 20th century, a minority revival of Waaqeffanna has taken place, particularly among some Oromo.')],
 ['wiki:Waaq'], img='File:Irrecha ritual.jpg', dateNote='Religious tradition of uncertain age; living and revived traditions'),

X('beaivi', 'Beaivi: the Sámi deity of the sun, spring and reindeer', 'myth', 'myth-legend', 3, 1600, ['oral tradition', 'textual', 'ethnographic', 'iconographic'],
 'Beaivi is the sun deity of the Sámi and bears the same name as the sun itself. Associated with spring and the fertility of plants and animals, especially reindeer, the sun was depicted on Sámi drums: as a circle on northern drums and as a central square with four radiating lines on southern drums.',
 [('Regional Sámi traditions', 'In southern Sápmi the sun deity is female, while among the Skolt Sámi and on the Kola Peninsula it is male. Samuel Rheen recorded Beaivi as the mother of all living things.'), ('Missionary suppression', 'Christian missionaries opposed Sámi religious practices. Sigvard Kildal is said to have burned more than forty Sámi altars in Ofoten in 1722.')],
 ['wiki:Beaivi'], img='File:Beivve_Sun_symbol.png', dateNote='Sámi tradition of uncertain age; recorded in early modern accounts'),

X('semar', 'Semar: the divine clown and guardian spirit of Java', 'myth', 'myth-legend', 3, 1358, ['oral tradition', 'textual', 'iconographic', 'archaeological'],
 'Semar is a clown servant in Javanese wayang shadow plays who is also regarded as a wise divine being and the guardian spirit of Java. The earliest known depiction is a relief of 1358 from the Majapahit period. In some accounts he is the god Sang Hyang Ismaya in human form.',
 [('Indigenous deity', 'One hypothesis holds that Semar and his sons were older indigenous Javanese gods, reduced to the role of servants when heroes from Indian epics were adopted.'), ('Indian dramatic influence', 'Semar also resembles the vidushaka, the clown figure of Indian Sanskrit drama, suggesting another possible source.'), ('Differing Javanese genealogies', 'Some Javanese stories make Semar the elder brother of Batara Guru, king of the gods. Another genealogy makes him a son of Adam and Eve.')],
 ['wiki:Semar'], img='File:Wayang Kulit of Semar.jpg', dateNote='Origin uncertain; first known depiction 1358; continuing tradition'),

X('palden-lhamo', 'Palden Lhamo: wrathful protectress of Tibet in Buddhist tradition', 'myth', 'myth-legend', 3, 1600, ['textual', 'oral tradition', 'iconographic'],
 'Palden Lhamo, meaning Glorious Goddess, is a female protector deity of Tibetan Vajrayana Buddhism. Tibetan Buddhists consider her an enlightened being and the principal protectress of Tibet. She is especially associated with the Dalai Lamas and is also venerated in Mongolia.',
 [('Buddhist religious understanding', 'The Gelug school generally regards Palden Lhamo as a wrathful emanation of Tara. In one narrative, she tried repeatedly and unsuccessfully to convert her husband, the wicked king of Lanka, to Buddhism.'), ('Multiple identities', 'The name Palden Lhamo can refer to a range of wrathful female protectors. She appears independently or in association with other deities such as Mahakala and Ekajati.')],
 ['wiki:Palden_Lhamo'], img='File:Palden_Lhamo,_Tawang_Monastery.jpg', dateNote='Tibetan Buddhist tradition of uncertain age; living tradition'),

X('bulul', 'Bulul: Ifugao ancestral figures guarding the rice harvest', 'history', 'confirmed', 3, 1800, ['ethnographic', 'oral tradition', 'archaeological'],
 'Bulul are carved wooden figures made by the Ifugao and Kalanguya peoples of northern Luzon in the Philippines. Representing ancestors, they are placed with rice in houses and granaries and are used in ceremonies connected with rice growing and healing.',
 [('Ifugao beliefs', 'Ifugao tradition holds that a priest’s ritual empowers a bulul and that ancestral spirits associated with it protect and multiply the rice. Mishandling the figures risks bringing sickness.'), ('Cultural and artistic interpretation', 'Bulul are also studied as expressions of Ifugao carving skill and of the relationship between agriculture, ancestry and household ritual.')],
 ['wiki:Bulul'], img='File:Ifugao_sculpture_Louvre_70-1999-4-1.jpg', dateNote='Ifugao tradition of uncertain age; continuing tradition', statusNote='Objects and rituals are documented; the ancestral spirits are a matter of belief'),

X('ekeko', 'Ekeko: Andean figure of abundance and the Alasitas festival', 'myth', 'myth-legend', 3, 300, ['archaeological', 'ethnographic', 'oral tradition'],
 'Ekeko, or Iqiqu in modern Aymara spelling, is a figure of abundance and prosperity among peoples of the Altiplano. Depicted as a man laden with food and household goods, Ekeko is central to the Alasitas fair held on 24 January in La Paz, Bolivia. A disputed statuette that the Aymara consider an Ekeko was returned from Switzerland to Bolivia in 2014.',
 [('Ancient Andean origins', 'Ekeko is commonly traced to pre-Columbian Andean religion. Carlos Ponce Sanginés considered certain anthropomorphic figures from the Inca period predecessors of the colonial Ekeko, while others connect earlier offerings of miniatures to Tiwanaku.'), ('Seasonal festivals', 'Antonio Paredes Candia interpreted early figurines as remains of sacred festivities at the summer solstice in the Southern Hemisphere. Arthur Posnansky described Tiwanaku offerings of miniatures representing things people wished to obtain.')],
 ['wiki:Ekeko'], img='File:Ekeko.jpg', dateNote='Pre-Columbian roots; living tradition'),

X('qat-vanuatu', 'Qat: creator and culture hero of the Banks Islands, Vanuatu', 'myth', 'myth-legend', 3, 1880, ['oral tradition', 'linguistic', 'ethnographic'],
 'Qat is the principal figure in the oral mythology of the Banks Islands of northern Vanuatu. Stories credit Qat with creating the islands, people, night and several social customs. In one account Qat carved the first people from dracaena wood and brought them to life with drumming.',
 [('Banks Islands oral tradition', 'Although Qat was not formally worshipped, islanders attribute aspects of the world and their culture, including marriage rules and a special song language, to Qat. Related figures occur elsewhere in Vanuatu under the name Tagaro.'), ('Linguistic reconstruction', 'Linguists reconstruct the various local forms of Qat’s name to an ancestral Proto-Torres–Banks word, connecting the name with initiation societies and ritual dances associated with ancestral spirits.')],
 ['wiki:Qat_(deity)'], img='File:Banks Islands, Vanuatu, Sentinel-2.jpg', dateNote='Oral tradition of uncertain age; first documented in the late 19th century'),

X('kurma', 'Kurma: Vishnu’s tortoise incarnation and the turtle supporting the world', 'myth', 'myth-legend', 3, -500, ['textual', 'iconographic'],
 'Kurma, the tortoise, is counted as the second of the ten principal incarnations of Vishnu in Hindu tradition. Kurma plays a prominent part in the story of the churning of the Ocean of Milk and is identified with Akupara, the world turtle that supports the Earth.',
 [('Vedic origins', 'Early Vedic literature refers to a tortoise figure associated with the sage Kashyapa. Later Puranic texts developed Kurma as an incarnation of Vishnu.'), ('Place among Vishnu’s incarnations', 'Kurma is listed second in the Dashavatara, the ten principal incarnations of Vishnu, the preserver deity in Hinduism.'), ('Cosmological image', 'Kurma is identified with Akupara, the World-Turtle said to support the Earth.')],
 ['wiki:Kurma'], img='File:Kurma_Avatar_by_Raja_Ravi_Varma.jpg', dateNote='Roots in Vedic literature; developed in later Puranic texts; date shown is approximate'),

X('ixchel', 'Ixchel: Maya goddess of midwifery and medicine', 'myth', 'myth-legend', 3, 300, ['textual', 'archaeological', 'iconographic'],
 'Ixchel, or Ix Chel, is the sixteenth-century name recorded for a Maya goddess of childbirth and medicine. Diego de Landa described physicians and diviners celebrating a feast involving her during the month of Zip. Karl Taube identified her with Goddess O, an aged woman with jaguar features depicted in the codices.',
 [('Aged goddess of midwifery and medicine', 'Taube’s identification connects Ixchel with Goddess O and with a Classic Maya vessel showing childbirth attended by elderly female figures.'), ('Earlier identification as a moon goddess', 'Ixchel was formerly often identified as the Yucatec moon goddess because both were linked to fertility. Critics note that colonial and ethnographic sources do not directly identify her as the moon, and that the Classic Maya moon goddess is shown as a young woman.')],
 ['wiki:Ixchel'], img='File:Ixchel_Dresden.jpg', end=1600, dateNote='Classic Maya period to sixteenth-century colonial records'),

]

# --- part 4: Catastrophes, forged documents, anomalies & UFO reports ---
E+=[
X('china-floods-1931', '1931 China floods: catastrophe along the Yangtze and Huai rivers', 'history', 'confirmed', 3, 1931, ['textual', 'meteorological', 'historical records'],
 'From June to August 1931, floods devastated central China, affecting cities including Wuhan and Nanjing. Melting snow and unusually heavy rain followed several years of drought. Death estimates vary widely; an official report attributed two million deaths to drowning or lack of food.',
 [('Meteorological and social causes', 'Historical accounts attribute the floods to snowmelt and exceptionally heavy rainfall. The disaster also coincided with civil conflict, the Great Depression and Japanese invasion, which complicated relief.'), ('Anger of the Dragon King', 'A Dragon King temple in Wuhan had been demolished shortly before the floods during an anti-superstition campaign. Many local people linked the disaster to the anger of the Dragon King, and local officials subsequently performed rituals to the deity.')],
 ['wiki:1931_China_floods'], img='File:Hankow_city_hall.jpg', dateNote='1931'),

X('burchardi-flood-1634', 'Burchardi flood of 1634: the North Sea storm surge that broke up the island of Strand', 'history', 'confirmed', 3, 1634, ['textual', 'historical records'],
 'On the night of 11–12 October 1634, a storm tide overwhelmed dikes on the North Sea coast of North Frisia, Dithmarschen and southwestern Jutland. Between 8,000 and 15,000 people drowned. Most of the island of Strand was washed away, leaving Nordstrand, Pellworm and several smaller halligen.',
 [('War and neglected dikes', 'The flood occurred during the Thirty Years’ War. Conflict and earlier floods and ice had damaged coastal defences, and the dikes had been insufficiently maintained.'), ('Divine punishment', 'Contemporaries commonly interpreted the flood as a punishment sent by God.')],
 ['wiki:Burchardi_flood'], img='File:Die_erschreckliche_Wasser-Fluth_(Burchardiflut_1634,_Stich).jpg', dateNote='11–12 October 1634'),

X('agadir-earthquake-1960', '1960 Agadir earthquake: a shallow earthquake that devastated a Moroccan city', 'history', 'confirmed', 3, 1960, ['geological', 'historical records'],
 'On 29 February 1960, an earthquake of moment magnitude 5.8 struck near Agadir, Morocco. Despite its moderate magnitude, it killed between 12,000 and 15,000 people, about a third of the city’s population, making it the deadliest recorded earthquake in Moroccan history.',
 [('Shallow depth and proximity', 'Seismologists and engineers attributed the destruction partly to the earthquake’s shallow depth of about 15 kilometres and its closeness to the city.'), ('Building vulnerability', 'They also identified unsatisfactory construction methods as a major reason for the scale of destruction.')],
 ['wiki:1960_Agadir_earthquake', 'url:https://earthquake.usgs.gov/earthquakes/eventpage/iscgem878424|M 5.8 earthquake, Agadir, Morocco, 29 February 1960 - USGS|scientific'], img='File:AgadirEarthquakeBuilding1.jpg', dateNote='29 February 1960'),

X('mount-lamington-1951', '1951 eruption of Mount Lamington: a Papua New Guinean mountain revealed as a volcano', 'history', 'confirmed', 3, 1951, ['geological', 'historical records', 'volcanological'],
 'Mount Lamington in Oro Province, Papua New Guinea, was a forested peak that had not been recognised as a volcano before it erupted in January 1951. A violent eruption on 21 January blew away much of its northern side and sent pyroclastic flows across the surrounding area. About 3,000 people died and more than 5,000 were made homeless.',
 [('Unrecognised volcanic hazard', 'Before 1951 the peak had not been identified as a volcano, so the eruption revealed a previously unrecognised hazard.'), ('Scientific observation during the eruption', 'Tony Taylor, a former Australian Army warrant officer who became a volcanologist, studied the volcano during the eruptive cycle.')],
 ['wiki:Mount_Lamington'], img='File:Mount_Lamington_1951.jpg', dateNote='January–March 1951'),

X('archaic-mark-forgery', 'Archaic Mark: a Gospel manuscript exposed as a modern forgery', 'history', 'debunked', 3, 1890, ['textual', 'palaeographic'],
 'Codex 2427, formerly known as Archaic Mark, is a small illuminated Greek manuscript of the Gospel of Mark held by the University of Chicago. It was found among the possessions of the Athenian collector John Askitopoulos after his death in 1917. Scholars had assigned it dates ranging from the 13th to the 18th century until 2006, when it was shown to be a forgery no older than the late 19th century.',
 [('Earlier view as an ancient or medieval manuscript', 'The manuscript was made in the style of a medieval codex, and some scholars considered its unusual omissions possibly significant for the history of the Gospel text.'), ('Exposure through digital images', 'After digital images were published online in early 2006, Stephen Carlson showed that the text closely followed a modern printed edition by Buttmann, demonstrating that it was a recent fabrication.')],
 ['wiki:Minuscule_2427'], img='File:Archaic_mark_session.jpg', end=2006, changed='In 2006, online publication of digital images enabled the manuscript to be identified as a forgery.', dateNote='Created no earlier than the late 19th century; exposed in 2006'),

X('casket-letters', 'Casket letters: disputed letters linking Mary, Queen of Scots, to Darnley’s murder', 'history', 'disputed', 3, 1567, ['textual'],
 'The Casket letters are eight letters and some sonnets said to have been written by Mary, Queen of Scots, to the Earl of Bothwell in early 1567. Scottish lords opposed to Mary presented them as evidence that she had been involved in the murder of her husband, Lord Darnley. The originals are lost and the texts survive only in copies.',
 [('Authentic correspondence', 'Mary’s opponents presented the letters as genuine writings by the queen and used them to support accusations against her.'), ('Forgeries', 'Mary’s contemporary supporters dismissed the letters as complete forgeries or as letters written by her servant Mary Beaton. Some historians likewise argue that they were fabricated to discredit her.')],
 ['wiki:Casket_letters'], img='File:Maryincaptivity.jpg', dateNote='1567'),

X('green-fireballs', 'Green fireballs: unexplained bright lights over New Mexico in the late 1940s', 'history', 'disputed', 3, 1948, ['eyewitness testimony', 'official investigations'],
 'Since late 1948, bright green fireballs have been reported, especially in the southwestern United States. Civilian and military aircrews reported them in New Mexico near sensitive installations. A February 1949 conference at Los Alamos did not identify their origin. The observation programme Project Twinkle ended with the official conclusion that the phenomena were probably natural.',
 [('Bright meteors', 'The main conventional explanation is that the fireballs were bolides, exceptionally bright meteors, possibly containing magnesium and nickel.'), ('Military or foreign activity', 'Some officials suspected foreign experiments. Other proposals have included secret military aircraft and effects of atomic weapons tests.'), ('Extraterrestrial interpretation', 'Some UFO researchers have suggested that the green fireballs were artificial objects of extraterrestrial origin.')],
 ['wiki:Green_fireballs', 'url:https://apod.nasa.gov/apod/ap981120.html|APOD: 1998 November 20 - Green Fireball - NASA Science|scientific'], img='File:Bolide.jpg', dateNote='From 1948'),

X('arecibo-message-1974', 'Arecibo message: a radio message carrying information about humanity sent toward a star cluster', 'history', 'confirmed', 3, 1974, ['historical records', 'scientific'],
 'On 16 November 1974, the Arecibo radio telescope in Puerto Rico transmitted a 1,679-bit message toward the globular cluster Messier 13, about 25,000 light-years away. Designed mainly by Frank Drake and colleagues, it encoded numbers, chemical elements, DNA, a human figure, the Solar System and the telescope. It was intended primarily as a demonstration of human technological achievement.',
 [('Demonstration rather than conversation', 'The creators presented the transmission as a demonstration. Because of the distance to Messier 13, a reply could not return for at least 50,000 years.'), ('Chilbolton crop formation', 'In 2001 a crop formation resembling an altered version of the message appeared near the Chilbolton radio telescope in Hampshire, England. Some interpreted it as an extraterrestrial reply, while the SETI Institute said there was no evidence of an origin other than on Earth.')],
 ['wiki:Arecibo_message'], img='File:Arecibo message.svg', dateNote='16 November 1974'),

X('longyou-caves', 'Longyou Caves: vast hand-cut underground chambers in Zhejiang, China', 'history', 'confirmed', 3, -200, ['archaeological', 'textual'],
 'The Longyou Caves in Zhejiang, China, are 24 artificial sandstone caverns, each with an average floor area of more than 1,000 square metres. Local farmers rediscovered the first chamber in 1992 while draining a pond. Their date and purpose remain uncertain; a seventeenth-century poem mentions them, and clay from pots dated between 206 BCE and 23 CE was found in silt inside.',
 [('Early date from pottery', 'Clay associated with pottery from the Han period has been cited as evidence that the caves are more than 2,000 years old.'), ('Qin military construction', 'Official Chinese authorities state that the caves were built for military purposes during the Qin dynasty under Qin Shi Huang. No surviving historical document records their construction.')],
 ['wiki:Longyou_Caves'], img='File:Longyou_Xiaonanhai_Shishi_2016.12.11_16-10-51.jpg', dateNote='Date of construction unknown; associated pottery c. 206 BCE–23 CE; rediscovered 1992', statusNote='The caves are real; their date and original purpose are uncertain'),

X('laotian-rock-rat', 'Laotian rock rat: a living relative of a rodent family thought extinct', 'history', 'confirmed', 3, 2005, ['zoological', 'genetic', 'palaeontological'],
 'The Laotian rock rat, or kha-nyou, is a rodent of the Khammouan region of Laos. Biologist Robert Timmins found specimens sold as meat in a market in Thakhek in 1996, and Paulina Jenkins and colleagues formally described the species in 2005.',
 [('A new rodent family', 'Jenkins and colleagues considered the animal sufficiently different from other living rodents to place it in a new family, Laonastidae.'), ('Survivor of an ancient lineage', 'In 2006 Mary Dawson and colleagues proposed that it belongs to the Diatomyidae, a family previously known from fossils and thought to have become extinct about 11 million years ago.')],
 ['wiki:Laotian_rock_rat'], img='File:Laonastes_aenigmamus_-_young_male_JP_Hugot_PLOS_ONE.jpg', dateNote='Specimens found 1996; described 2005'),

]
