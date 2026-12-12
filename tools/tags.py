# categories / threads per entry id (merged into entries.json by apply_tags)
C={
'big-bang':'science-cosmos','earth-forms':'science-cosmos','great-oxidation':'science-cosmos','cambrian':'science-cosmos',
'kpg':'science-cosmos catastrophes','dragons-fossils':'myth-legend science-cosmos','first-homo':'science-cosmos archaeology',
'homo-sapiens':'science-cosmos archaeology','toba':'catastrophes science-cosmos','neanderthal-dna':'science-cosmos archaeology',
'sulawesi-art':'archaeology','chauvet':'archaeology','americas-peopling':'archaeology history','mwp1a':'science-cosmos catastrophes',
'younger-dryas':'science-cosmos catastrophes','lost-civilisation':'lost-civilisations anomalies','gobekli-tepe':'archaeology anomalies',
'sundaland':'catastrophes lost-civilisations','aboriginal-coast':'myth-legend catastrophes','doggerland':'catastrophes archaeology',
'black-sea-flood':'catastrophes','catalhoyuk':'archaeology','writing':'history archaeology','stonehenge':'archaeology history',
'great-pyramid':'archaeology history anomalies','sphinx-water':'archaeology anomalies lost-civilisations','gilgamesh':'myth-legend religion',
'yu-flood':'myth-legend catastrophes history','thera':'catastrophes archaeology','exodus':'religion history','bronze-collapse':'history catastrophes',
'troy':'history archaeology myth-legend','genesis-flood':'religion myth-legend','manu':'religion myth-legend','deucalion':'myth-legend',
'atlantis':'myth-legend lost-civilisations','enoch':'religion myth-legend aliens-ufo','antikythera':'archaeology science-cosmos anomalies',
'popol-vuh':'myth-legend religion','pangu':'myth-legend','ragnarok':'myth-legend religion','vinland':'history archaeology',
'arthur':'myth-legend history','shroud':'religion anomalies','printing':'history','heliocentrism':'science-cosmos history religion',
'tunguska':'catastrophes science-cosmos anomalies','piltdown':'hoaxes science-cosmos','plate-tectonics':'science-cosmos','moon-landing':'history science-cosmos',
'oumuamua':'science-cosmos anomalies','uap-hearing-2023':'aliens-ufo anomalies history','eht-m87':'science-cosmos','gunung-padang':'archaeology lost-civilisations hoaxes'}
T={'flood-myths':'gilgamesh genesis-flood manu deucalion yu-flood popol-vuh aboriginal-coast black-sea-flood mwp1a doggerland sundaland younger-dryas',
'lost-civilisations':'lost-civilisation atlantis sundaland sphinx-water gunung-padang gobekli-tepe younger-dryas great-pyramid thera',
'sky-beings':'enoch uap-hearing-2023',
'cosmic-impacts':'kpg younger-dryas tunguska',
'changed-understanding':'earth-forms kpg homo-sapiens americas-peopling neanderthal-dna plate-tectonics heliocentrism troy vinland piltdown gunung-padang gobekli-tepe',
'dragons-and-fossils':'dragons-fossils kpg'}
def apply(entries):
  for e in entries:
    e['categories']=C[e['id']].split()
    e['threads']=[t for t,ids in T.items() if e['id'] in ids.split()]
# --- batch 2
C.update({'kenneth-arnold':'aliens-ufo anomalies','roswell':'aliens-ufo anomalies history','project-blue-book':'aliens-ufo history','betty-barney-hill':'aliens-ufo',
'chariots-of-the-gods':'aliens-ufo lost-civilisations','rendlesham':'aliens-ufo anomalies','phoenix-lights':'aliens-ufo anomalies','nimitz-tic-tac':'aliens-ufo anomalies',
'fermi-paradox':'science-cosmos aliens-ufo','wow-signal':'science-cosmos aliens-ufo anomalies','oklo':'science-cosmos anomalies','nazca-lines':'archaeology anomalies',
'baghdad-battery':'archaeology anomalies','voynich':'anomalies history','dropa-stones':'hoaxes aliens-ufo','piri-reis':'history anomalies lost-civilisations',
'fast-radio-bursts':'science-cosmos anomalies','tabbys-star':'science-cosmos anomalies aliens-ufo','crop-circles':'hoaxes anomalies','cottingley-fairies':'hoaxes',
'silurian-hypothesis':'science-cosmos lost-civilisations','sumerian-king-list':'myth-legend religion history','puma-punku':'archaeology anomalies lost-civilisations',
'baalbek':'archaeology anomalies','bosnian-pyramids':'hoaxes lost-civilisations','nebra-sky-disc':'archaeology science-cosmos','kensington-runestone':'history hoaxes',
'indus-valley':'history archaeology','rome-founding':'myth-legend history','rome-fall':'history','mazama-klamath':'myth-legend catastrophes science-cosmos',
'wegener':'science-cosmos','anunnaki':'myth-legend religion aliens-ufo','vimanas':'myth-legend religion aliens-ufo','dogon-sirius':'myth-legend aliens-ufo science-cosmos',
'nephilim':'religion myth-legend','ezekiel-wheel':'religion aliens-ufo','miracle-of-sun':'religion anomalies','loch-ness':'hoaxes myth-legend','bigfoot-film':'anomalies'})
def addt(t,ids): T[t]=(T.get(t,'')+' '+ids).strip()
addt('sky-beings','chariots-of-the-gods anunnaki vimanas dogon-sirius nephilim ezekiel-wheel betty-barney-hill sumerian-king-list')
addt('lost-civilisations','chariots-of-the-gods silurian-hypothesis puma-punku baalbek bosnian-pyramids piri-reis sumerian-king-list nazca-lines')
addt('ufo-encounters','kenneth-arnold roswell project-blue-book betty-barney-hill rendlesham phoenix-lights nimitz-tic-tac uap-hearing-2023 wow-signal')
addt('hoaxes-exposed','piltdown crop-circles cottingley-fairies loch-ness dropa-stones gunung-padang')
addt('flood-myths','sumerian-king-list')
addt('changed-understanding','wegener nebra-sky-disc roswell')
# --- batch 3
C.update({
'great-zimbabwe':'history archaeology lost-civilisations',
'mapungubwe':'history archaeology',
'aksum':'history archaeology',
'nok-culture':'archaeology history',
'mansa-musa':'history',
'benin-bronzes':'history archaeology',
'blombos':'archaeology science-cosmos',
'border-cave':'archaeology science-cosmos',
'meroe':'history archaeology',
'laetoli':'science-cosmos archaeology',
'jomon-pottery':'archaeology history',
'sanxingdui':'archaeology anomalies lost-civilisations',
'xia-dynasty':'history archaeology',
'harappan-script':'history archaeology anomalies',
'angkor':'history archaeology',
'nan-madol':'archaeology lost-civilisations anomalies',
'rapa-nui-moai':'archaeology history anomalies',
'lapita':'archaeology history',
'wandjina':'myth-legend religion archaeology',
'kupe':'myth-legend history',
'cahokia':'archaeology history',
'teotihuacan':'archaeology history',
'olmec-heads':'archaeology history anomalies',
'caral':'archaeology history',
'monte-verde':'archaeology history',
'clovis-first':'archaeology history',
'ica-stones':'hoaxes anomalies',
'acambaro-figures':'hoaxes',
'quetzalcoatl':'myth-legend religion',
'viracocha':'myth-legend religion',
'westall-ufo':'aliens-ufo anomalies',
'ruwa-ariel':'aliens-ufo anomalies',
'vela-incident':'anomalies history science-cosmos',
'mokele-mbembe':'myth-legend anomalies',
'popobawa':'myth-legend',
'nyaminyami':'myth-legend catastrophes',
'wilusa':'history archaeology myth-legend',
'izanagi-izanami':'myth-legend religion',
'bunjil':'myth-legend religion',
'curuca-event':'catastrophes science-cosmos anomalies',
})
addt('lost-civilisations','great-zimbabwe sanxingdui nan-madol rapa-nui-moai')
addt('hoaxes-exposed','ica-stones acambaro-figures')
addt('ufo-encounters','westall-ufo ruwa-ariel')
addt('sky-beings','wandjina quetzalcoatl viracocha')
addt('flood-myths','nyaminyami')
addt('cosmic-impacts','vela-incident curuca-event')
addt('changed-understanding','great-zimbabwe monte-verde clovis-first wilusa')
addt('giant-monuments','great-zimbabwe nan-madol rapa-nui-moai baalbek puma-punku olmec-heads teotihuacan angkor cahokia meroe')
addt('cryptids','mokele-mbembe loch-ness bigfoot-film')
addt('stories-proven-true','wilusa troy great-zimbabwe')
# --- batch 4
C.update({
'lalibela':'history archaeology religion',
'kilwa':'history archaeology',
'timbuktu-manuscripts':'history',
'ishango-bone':'archaeology science-cosmos anomalies',
'prester-john':'myth-legend religion history lost-civilisations',
'qin-mausoleum':'archaeology history anomalies',
'borobudur':'archaeology history religion',
'zheng-he':'history hoaxes',
'homo-floresiensis':'science-cosmos archaeology myth-legend',
'siberian-ice-maiden':'archaeology history',
'chaco-canyon':'archaeology science-cosmos',
'kennewick-man':'archaeology science-cosmos',
'polynesia-america-contact':'history archaeology science-cosmos',
'budj-bim':'archaeology catastrophes myth-legend',
'cascadia-1700':'catastrophes history myth-legend',
'sn-1054':'science-cosmos history',
'volcanic-winter-536':'catastrophes history science-cosmos',
'giant-impact-moon':'science-cosmos catastrophes',
'great-dying':'science-cosmos catastrophes',
'draupner-wave':'science-cosmos anomalies',
'anansi':'myth-legend religion',
'rainbow-serpent':'myth-legend religion',
'maui':'myth-legend',
'pele':'myth-legend religion catastrophes',
'five-suns':'myth-legend religion catastrophes',
'el-dorado':'myth-legend lost-civilisations archaeology',
'nuwa':'myth-legend religion',
'bakunawa':'myth-legend science-cosmos',
'naga-fireballs':'myth-legend anomalies',
'kumari-kandam':'myth-legend lost-civilisations',
'nuremberg-1561':'aliens-ufo anomalies history',
'tehran-1976':'aliens-ufo anomalies',
'colares-1977':'aliens-ufo anomalies',
'valentich-1978':'aliens-ufo anomalies',
'hessdalen-lights':'anomalies science-cosmos aliens-ufo',
'aaro-2024':'aliens-ufo history',
'cardiff-giant':'hoaxes',
'fujimura-hoax':'hoaxes archaeology',
'coelacanth':'science-cosmos anomalies',
'laigle-meteorites':'science-cosmos history',
'lemuria-mu':'lost-civilisations myth-legend hoaxes',
})
addt('flood-myths','nuwa five-suns kumari-kandam cascadia-1700 rainbow-serpent')
addt('lost-civilisations','kumari-kandam lemuria-mu el-dorado prester-john')
addt('sky-beings','nuremberg-1561')
addt('cosmic-impacts','giant-impact-moon laigle-meteorites great-dying')
addt('changed-understanding','kennewick-man polynesia-america-contact homo-floresiensis coelacanth laigle-meteorites draupner-wave lemuria-mu cascadia-1700 giant-impact-moon fujimura-hoax')
addt('ufo-encounters','nuremberg-1561 tehran-1976 colares-1977 valentich-1978 hessdalen-lights aaro-2024')
addt('hoaxes-exposed','cardiff-giant fujimura-hoax prester-john')
addt('giant-monuments','lalibela borobudur chaco-canyon qin-mausoleum')
addt('cryptids','homo-floresiensis coelacanth')
addt('stories-proven-true','cascadia-1700 coelacanth draupner-wave laigle-meteorites el-dorado budj-bim qin-mausoleum pele polynesia-america-contact')
addt('deep-oral-memory','budj-bim cascadia-1700 pele mazama-klamath aboriginal-coast homo-floresiensis kumari-kandam wilusa')
addt('serpent-beings','rainbow-serpent bakunawa naga-fireballs nyaminyami quetzalcoatl')
addt('lost-continents','atlantis lemuria-mu kumari-kandam sundaland doggerland')
addt('sky-omens','sn-1054 nuremberg-1561 volcanic-winter-536 bakunawa miracle-of-sun')
addt('world-ages-and-resets','five-suns popol-vuh ragnarok viracocha')
addt('creation-myths','pangu izanagi-izanami bunjil nuwa rainbow-serpent maui pele five-suns popol-vuh viracocha anansi')
addt('volcanoes-and-memory','budj-bim pele mazama-klamath thera toba volcanic-winter-536')
addt('giants-and-little-people','nephilim cardiff-giant homo-floresiensis')
addt('ocean-voyagers','zheng-he polynesia-america-contact kupe lapita maui vinland')
addt('mass-extinctions','great-dying kpg')
# --- batch 5
C.update({
'vredefort':'science-cosmos catastrophes',
'homo-naledi':'science-cosmos archaeology',
'madjedbebe':'archaeology history',
'lake-mungo':'archaeology history religion',
'nabta-playa':'archaeology science-cosmos anomalies',
'kerma':'history archaeology',
'punt':'history archaeology',
'queen-of-sheba':'myth-legend religion history',
'ife-heads':'history archaeology lost-civilisations',
'sundiata':'myth-legend history',
'mali-atlantic-voyage':'history anomalies',
'jiahu-symbols':'archaeology history anomalies',
'oracle-bones':'history archaeology religion',
'plain-of-jars':'archaeology history myth-legend',
'genghis-tomb':'history myth-legend anomalies',
'xu-fu':'history myth-legend',
'tambora-1815':'catastrophes history science-cosmos lost-civilisations',
'kuk-swamp':'archaeology history',
'kuwae':'myth-legend catastrophes science-cosmos',
'haasts-eagle':'science-cosmos myth-legend',
})
addt('cosmic-impacts','vredefort')
addt('changed-understanding','homo-naledi madjedbebe lake-mungo kerma ife-heads oracle-bones')
addt('ancient-astronomy','nabta-playa stonehenge chaco-canyon nebra-sky-disc antikythera sn-1054 ishango-bone')
addt('ocean-voyagers','punt mali-atlantic-voyage xu-fu')
addt('serpent-beings','queen-of-sheba')
addt('sacred-relics','queen-of-sheba shroud')
addt('lost-civilisations','ife-heads tambora-1815')
addt('deep-oral-memory','sundiata kuwae haasts-eagle')
addt('origins-of-writing','writing harappan-script jiahu-symbols oracle-bones')
addt('dragons-and-fossils','oracle-bones')
addt('stories-proven-true','oracle-bones haasts-eagle')
addt('giants-and-little-people','plain-of-jars')
addt('giant-monuments','plain-of-jars kerma')
addt('hidden-tombs','genghis-tomb qin-mausoleum')
addt('volcanoes-and-memory','tambora-1815 kuwae')
addt('lost-continents','kuwae')
C.update({
'serpent-mound':'archaeology history religion',
'mound-builders-myth':'hoaxes lost-civilisations history',
'amazon-cities':'archaeology history lost-civilisations',
'maya-collapse':'history archaeology catastrophes',
'cortes-quetzalcoatl':'history myth-legend religion',
'tokoloshe':'myth-legend anomalies',
'mami-wata':'myth-legend religion',
'ram-setu':'myth-legend religion science-cosmos anomalies',
'yonaguni':'archaeology lost-civilisations anomalies',
'sunken-dwarka':'myth-legend religion archaeology lost-civilisations',
'crystal-skulls':'hoaxes anomalies',
'maya-2012':'hoaxes myth-legend catastrophes',
'nazca-mummies':'hoaxes aliens-ufo',
'utsuro-bune':'myth-legend aliens-ufo anomalies',
'varginha-1996':'aliens-ufo anomalies',
'kaikoura-1978':'aliens-ufo anomalies',
'okapi':'science-cosmos anomalies myth-legend',
'giant-squid':'science-cosmos myth-legend anomalies',
})
addt('serpent-beings','serpent-mound mami-wata')
addt('sky-omens','serpent-mound cortes-quetzalcoatl')
addt('lost-civilisations','mound-builders-myth amazon-cities yonaguni sunken-dwarka')
addt('hoaxes-exposed','mound-builders-myth crystal-skulls nazca-mummies')
addt('giants-and-little-people','mound-builders-myth tokoloshe')
addt('changed-understanding','mound-builders-myth amazon-cities cortes-quetzalcoatl okapi giant-squid')
addt('stories-proven-true','amazon-cities okapi giant-squid')
addt('giant-monuments','serpent-mound')
addt('civilisation-collapses','bronze-collapse rome-fall maya-collapse')
addt('lost-continents','ram-setu yonaguni mound-builders-myth')
addt('flood-myths','sunken-dwarka')
addt('world-ages-and-resets','maya-2012')
addt('ufo-encounters','utsuro-bune varginha-1996 kaikoura-1978')
addt('cryptids','okapi giant-squid')
# --- batch 6
C.update({
'lebombo-bone':'archaeology science-cosmos anomalies',
'green-sahara':'science-cosmos catastrophes archaeology',
'tassili-round-heads':'archaeology anomalies religion',
'lydenburg-heads':'archaeology history',
'igbo-ukwu':'archaeology history',
'sungbo-eredo':'archaeology history myth-legend',
'adams-calendar':'archaeology lost-civilisations aliens-ufo',
'thonis-heracleion':'archaeology history lost-civilisations',
'dendera-light':'archaeology anomalies religion',
'rain-queen':'history myth-legend religion',
})
addt('ancient-astronomy','lebombo-bone adams-calendar')
addt('changed-understanding','green-sahara igbo-ukwu thonis-heracleion')
addt('civilisation-collapses','green-sahara')
addt('sky-beings','adams-calendar')
addt('lost-civilisations','adams-calendar')
addt('giant-monuments','sungbo-eredo')
addt('serpent-beings','dendera-light')
addt('ancient-technology','dendera-light baghdad-battery antikythera vimanas')
addt('stories-proven-true','thonis-heracleion')
addt('sunken-cities','thonis-heracleion sunken-dwarka yonaguni atlantis kuwae')
addt('vanished-landscapes','green-sahara tassili-round-heads nabta-playa doggerland sundaland')
C.update({
'tanganyika-laughter':'history anomalies',
'liangzhu':'archaeology history catastrophes lost-civilisations',
'tarim-mummies':'archaeology science-cosmos anomalies',
'roopkund':'archaeology anomalies myth-legend catastrophes',
'hou-yi':'myth-legend catastrophes',
'dangun':'myth-legend religion history hoaxes',
'cheomseongdae':'archaeology science-cosmos history',
'xin-zhui':'archaeology history anomalies',
'imperial-regalia':'history myth-legend religion',
'laguna-copperplate':'history archaeology',
})
addt('collective-experiences','tanganyika-laughter popobawa ruwa-ariel miracle-of-sun phoenix-lights')
addt('civilisation-collapses','liangzhu')
addt('flood-myths','liangzhu')
addt('lost-civilisations','liangzhu')
addt('mummies','tarim-mummies xin-zhui siberian-ice-maiden')
addt('changed-understanding','tarim-mummies roopkund laguna-copperplate')
addt('deep-oral-memory','roopkund')
addt('sky-omens','hou-yi')
addt('world-ages-and-resets','hou-yi')
addt('sky-beings','dangun')
addt('hidden-tombs','dangun xin-zhui')
addt('knowledge-and-power','dangun imperial-regalia great-zimbabwe mound-builders-myth timbuktu-manuscripts kumari-kandam')
addt('sacred-kingship','rain-queen dangun imperial-regalia sumerian-king-list')
addt('ancient-astronomy','cheomseongdae laguna-copperplate')
addt('sacred-relics','imperial-regalia')
addt('serpent-beings','imperial-regalia')
addt('origins-of-writing','laguna-copperplate')
C.update({
'tasaday':'history hoaxes anomalies',
'iram-ubar':'myth-legend religion lost-civilisations archaeology',
'tooth-relic':'religion history',
'ningyo-mermaids':'hoaxes myth-legend anomalies',
'rongorongo':'history archaeology anomalies',
'roi-mata':'history archaeology myth-legend',
'haamonga':'archaeology science-cosmos myth-legend',
'seven-sisters':'myth-legend science-cosmos',
'menehune':'myth-legend lost-civilisations',
'kaimanawa-wall':'hoaxes lost-civilisations science-cosmos',
})
addt('hoaxes-exposed','tasaday ningyo-mermaids kaimanawa-wall')
addt('changed-understanding','tasaday rongorongo')
addt('knowledge-and-power','tasaday')
addt('lost-civilisations','iram-ubar kaimanawa-wall')
addt('lost-continents','iram-ubar')
addt('stories-proven-true','roi-mata')
addt('sacred-relics','tooth-relic')
addt('sacred-kingship','tooth-relic')
addt('mummies','ningyo-mermaids nazca-mummies')
addt('cryptids','ningyo-mermaids')
addt('origins-of-writing','rongorongo')
addt('ancient-astronomy','rongorongo haamonga seven-sisters')
addt('civilisation-collapses','rongorongo')
addt('hidden-tombs','roi-mata')
addt('deep-oral-memory','roi-mata seven-sisters menehune')
addt('giant-monuments','haamonga')
addt('giants-and-little-people','menehune')
addt('outsider-builder-claims','menehune kaimanawa-wall mound-builders-myth great-zimbabwe adams-calendar igbo-ukwu')
C.update({
'bunyip':'myth-legend anomalies science-cosmos',
'pakal-lid':'archaeology history aliens-ufo',
'sipan':'archaeology history',
'maya-script':'history archaeology',
'chichen-equinox':'archaeology science-cosmos anomalies',
'aztlan':'myth-legend lost-civilisations history',
'haudenosaunee-eclipse':'history science-cosmos myth-legend',
'thunderbird':'myth-legend religion science-cosmos',
'roanoke':'history anomalies',
'shag-harbour':'aliens-ufo anomalies',
})
addt('cryptids','bunyip thunderbird')
addt('dragons-and-fossils','bunyip thunderbird')
addt('deep-oral-memory','bunyip thunderbird haudenosaunee-eclipse aztlan')
addt('hidden-tombs','pakal-lid sipan')
addt('sky-beings','pakal-lid')
addt('mummies','sipan')
addt('origins-of-writing','maya-script')
addt('knowledge-and-power','maya-script')
addt('changed-understanding','maya-script')
addt('ancient-astronomy','chichen-equinox haudenosaunee-eclipse')
addt('serpent-beings','chichen-equinox thunderbird')
addt('lost-civilisations','aztlan')
addt('sky-omens','aztlan haudenosaunee-eclipse')
addt('disappearances','roanoke valentich-1978 mali-atlantic-voyage')
addt('ufo-encounters','shag-harbour')
# --- batch 7 (2026-10-19)
C.update({
'snowball-earth':'science-cosmos catastrophes',
'lomekwi':'archaeology science-cosmos',
'turkana-boy':'science-cosmos archaeology',
'dmanisi':'science-cosmos archaeology',
'peking-man':'science-cosmos archaeology history anomalies',
'apollo-11-cave':'archaeology myth-legend',
'tsodilo-python':'archaeology religion myth-legend',
'altamira':'archaeology history',
'otzi':'archaeology history science-cosmos',
'diquis-spheres':'archaeology anomalies lost-civilisations',
})
addt('human-origins','first-homo homo-sapiens laetoli homo-naledi homo-floresiensis neanderthal-dna border-cave lomekwi turkana-boy dmanisi peking-man')
addt('changed-understanding','snowball-earth lomekwi dmanisi altamira')
addt('lost-evidence','peking-man diquis-spheres timbuktu-manuscripts')
addt('disappearances','peking-man')
addt('knowledge-and-power','peking-man altamira')
addt('stories-proven-true','altamira')
addt('serpent-beings','tsodilo-python')
addt('creation-myths','tsodilo-python')
addt('mummies','otzi')
addt('lost-civilisations','diquis-spheres')
addt('giant-monuments','diquis-spheres')
addt('shapeshifters','apollo-11-cave')
C.update({
'delhi-iron-pillar':'archaeology history anomalies',
'nine-unknown-men':'myth-legend hoaxes',
'jiroft':'archaeology history lost-civilisations',
'mozu-kofun':'archaeology history',
'urashima-taro':'myth-legend anomalies',
'kakudmi':'myth-legend religion',
'kaguya-hime':'myth-legend aliens-ufo',
'kailasa':'archaeology history religion',
'shambhala':'myth-legend religion lost-civilisations',
'yeti':'myth-legend anomalies',
'death-worm':'myth-legend anomalies',
'baigong-pipes':'anomalies hoaxes',
})
addt('ancient-technology','delhi-iron-pillar baigong-pipes')
addt('outsider-builder-claims','delhi-iron-pillar kailasa')
addt('knowledge-and-power','nine-unknown-men mozu-kofun')
addt('hidden-kingdoms','nine-unknown-men shambhala prester-john el-dorado aztlan iram-ubar')
addt('origins-of-writing','jiroft')
addt('lost-civilisations','jiroft shambhala')
addt('lost-evidence','jiroft')
addt('hidden-tombs','mozu-kofun')
addt('sacred-kingship','mozu-kofun')
addt('giant-monuments','mozu-kofun kailasa')
addt('otherworld-visits','urashima-taro kakudmi')
addt('world-ages-and-resets','kakudmi shambhala')
addt('sky-beings','kaguya-hime')
addt('cryptids','yeti death-worm')
C.update({
'library-alexandria':'history',
'wagadu-bida':'myth-legend religion history',
'gedi':'history archaeology lost-civilisations',
'inkanyamba':'myth-legend anomalies',
'lake-nyos':'catastrophes science-cosmos myth-legend',
'black-death':'history catastrophes science-cosmos',
'green-children':'myth-legend anomalies aliens-ufo',
'dancing-plague':'history anomalies',
'salem':'history religion',
'oisin':'myth-legend',
'mary-celeste':'history anomalies',
})
addt('lost-evidence','library-alexandria')
addt('knowledge-and-power','library-alexandria salem')
addt('serpent-beings','wagadu-bida inkanyamba')
addt('civilisation-collapses','wagadu-bida gedi black-death')
addt('sacred-kingship','wagadu-bida')
addt('rain-and-drought','rain-queen wagadu-bida inkanyamba rainbow-serpent tsodilo-python nyaminyami')
addt('cryptids','inkanyamba')
addt('deep-oral-memory','lake-nyos wagadu-bida')
addt('stories-proven-true','lake-nyos')
addt('volcanoes-and-memory','lake-nyos')
addt('sky-omens','black-death')
addt('changed-understanding','black-death')
addt('otherworld-visits','green-children oisin')
addt('sky-beings','green-children')
addt('collective-experiences','dancing-plague salem')
addt('disappearances','mary-celeste')
C.update({
'hawaiki':'myth-legend religion history',
'min-min':'anomalies myth-legend aliens-ufo',
'yowie':'myth-legend anomalies',
'wendigo':'myth-legend religion',
'foo-fighters':'aliens-ufo anomalies history',
'dyatlov':'history anomalies',
'chelyabinsk':'science-cosmos catastrophes',
})
addt('ancestral-homelands','hawaiki aztlan kupe wagadu-bida dangun')
addt('ocean-voyagers','hawaiki')
addt('mysterious-lights','min-min foo-fighters hessdalen-lights naga-fireballs kaikoura-1978 phoenix-lights colares-1977')
addt('deep-oral-memory','min-min')
addt('cryptids','yowie')
addt('giants-and-little-people','yowie')
addt('shapeshifters','wendigo popobawa')
addt('ufo-encounters','foo-fighters')
addt('disappearances','dyatlov')
addt('cosmic-impacts','chelyabinsk')
addt('sky-omens','chelyabinsk')
# --- batch 8 (2026-10-20)
C.update({
'harbin-dragon-man':'science-cosmos archaeology',
'homo-luzonensis':'science-cosmos archaeology',
'chavin':'archaeology history religion',
'kuelap':'archaeology history lost-civilisations',
'paracas-skulls':'archaeology anomalies aliens-ufo',
'sacsayhuaman':'archaeology history anomalies',
'khipu':'history archaeology',
'paititi':'myth-legend lost-civilisations',
'llullaillaco':'archaeology history religion',
'fuente-magna':'archaeology anomalies',
})
addt('human-origins','harbin-dragon-man homo-luzonensis')
addt('changed-understanding','harbin-dragon-man homo-luzonensis khipu')
addt('lost-evidence','harbin-dragon-man')
addt('giants-and-little-people','homo-luzonensis')
addt('ocean-voyagers','homo-luzonensis')
addt('strange-sounds','chavin')
addt('underground-worlds','chavin')
addt('knowledge-and-power','chavin khipu')
addt('civilisation-collapses','chavin')
addt('giant-monuments','kuelap sacsayhuaman')
addt('lost-civilisations','kuelap')
addt('outsider-builder-claims','kuelap sacsayhuaman paracas-skulls fuente-magna')
addt('mummies','paracas-skulls llullaillaco')
addt('ancient-technology','sacsayhuaman')
addt('origins-of-writing','khipu fuente-magna')
addt('hidden-kingdoms','paititi')
addt('lost-treasures','paititi el-dorado genghis-tomb')
addt('returning-saviours','paititi quetzalcoatl cortes-quetzalcoatl arthur viracocha')
addt('hidden-tombs','llullaillaco')
addt('sacred-kingship','llullaillaco')
C.update({
'bmac':'archaeology history lost-civilisations',
'arkaim':'archaeology history anomalies',
'issyk-golden-man':'archaeology history',
'scythian-amazons':'myth-legend archaeology history',
'ulugh-beg':'history science-cosmos',
'tamgaly':'archaeology religion aliens-ufo',
'dead-sea-scrolls':'history religion archaeology',
'copper-scroll':'history religion archaeology',
'derinkuyu':'archaeology history',
'ark-covenant':'religion myth-legend',
'durupinar':'religion hoaxes anomalies',
'etemenanki':'history archaeology religion myth-legend',
})
addt('lost-civilisations','bmac')
addt('civilisation-collapses','bmac')
addt('changed-understanding','bmac')
addt('ancestral-homelands','arkaim')
addt('outsider-builder-claims','arkaim')
addt('ancient-astronomy','arkaim ulugh-beg tamgaly')
addt('hidden-tombs','issyk-golden-man')
addt('sacred-kingship','issyk-golden-man')
addt('origins-of-writing','issyk-golden-man')
addt('warrior-women','issyk-golden-man scythian-amazons')
addt('knowledge-and-power','ulugh-beg dead-sea-scrolls')
addt('lost-evidence','ulugh-beg')
addt('sky-beings','tamgaly')
addt('hoaxes-exposed','dead-sea-scrolls durupinar')
addt('stories-proven-true','dead-sea-scrolls')
addt('lost-treasures','copper-scroll ark-covenant')
addt('sacred-relics','copper-scroll ark-covenant')
addt('underground-worlds','derinkuyu')
addt('ancient-technology','derinkuyu')
addt('flood-myths','durupinar')
addt('giant-monuments','etemenanki')
addt('creation-myths','etemenanki')
C.update({
'ban-chiang':'archaeology history',
'srivijaya':'history archaeology lost-civilisations',
'orang-pendek':'myth-legend anomalies',
'manananggal':'myth-legend',
'night-marchers':'myth-legend religion anomalies',
'latte-stones':'archaeology history myth-legend',
'rai-stones':'history archaeology',
'john-frum':'history religion aliens-ufo',
'tamam-shud':'history anomalies',
})
addt('changed-understanding','ban-chiang srivijaya')
addt('ancient-technology','ban-chiang')
addt('lost-civilisations','srivijaya')
addt('civilisation-collapses','srivijaya')
addt('ocean-voyagers','srivijaya rai-stones latte-stones')
addt('cryptids','orang-pendek')
addt('giants-and-little-people','orang-pendek latte-stones')
addt('shapeshifters','manananggal')
addt('strange-sounds','night-marchers')
addt('sacred-kingship','night-marchers')
addt('deep-oral-memory','night-marchers rai-stones latte-stones')
addt('giant-monuments','latte-stones rai-stones')
addt('sky-beings','john-frum')
addt('returning-saviours','john-frum')
addt('collective-experiences','john-frum')
addt('disappearances','tamam-shud')
addt('stories-proven-true','tamam-shud')
C.update({
'jericho-tower':'archaeology history science-cosmos religion',
'cave-of-swimmers':'archaeology science-cosmos',
'bigo-chwezi':'archaeology history myth-legend religion',
'pied-piper':'myth-legend history anomalies',
'carrington-event':'science-cosmos catastrophes history',
'the-hum':'anomalies science-cosmos',
'baltic-anomaly':'aliens-ufo anomalies hoaxes',
})
addt('giant-monuments','jericho-tower bigo-chwezi')
addt('ancient-astronomy','jericho-tower')
addt('changed-understanding','jericho-tower cave-of-swimmers')
addt('vanished-landscapes','cave-of-swimmers green-sahara')
addt('rain-and-drought','cave-of-swimmers')
addt('sacred-kingship','bigo-chwezi')
addt('deep-oral-memory','bigo-chwezi')
addt('outsider-builder-claims','bigo-chwezi')
addt('disappearances','pied-piper bigo-chwezi')
addt('strange-sounds','pied-piper the-hum')
addt('underground-worlds','pied-piper')
addt('collective-experiences','pied-piper the-hum')
addt('otherworld-visits','pied-piper')
addt('sky-omens','carrington-event')
addt('mysterious-lights','carrington-event')
addt('ufo-encounters','baltic-anomaly')
addt('hoaxes-exposed','baltic-anomaly')
# --- batch 9
C.update({
'late-heavy-bombardment':'science-cosmos catastrophes',
'ediacaran-biota':'science-cosmos',
'lascaux':'archaeology science-cosmos',
'varna-gold':'archaeology history lost-civilisations',
'carnac':'archaeology myth-legend anomalies',
'newgrange':'archaeology myth-legend religion science-cosmos',
'skara-brae':'archaeology history catastrophes',
'knossos-labyrinth':'myth-legend archaeology history',
'delphi-oracle':'religion history science-cosmos anomalies',
'tollund-man':'archaeology history religion',
'steppe-migration':'history archaeology science-cosmos',
})
addt('cosmic-impacts','late-heavy-bombardment')
addt('changed-understanding','late-heavy-bombardment ediacaran-biota delphi-oracle steppe-migration')
addt('mass-extinctions','ediacaran-biota')
addt('lost-evidence','ediacaran-biota')
addt('ancient-astronomy','lascaux carnac newgrange')
addt('altered-states','lascaux delphi-oracle dancing-plague')
addt('origins-of-writing','lascaux')
addt('knowledge-and-power','varna-gold delphi-oracle')
addt('sacred-kingship','varna-gold newgrange tollund-man knossos-labyrinth')
addt('lost-civilisations','varna-gold')
addt('civilisation-collapses','varna-gold')
addt('giant-monuments','carnac newgrange')
addt('petrified-beings','carnac')
addt('otherworld-visits','newgrange tollund-man')
addt('underground-worlds','newgrange knossos-labyrinth')
addt('hidden-tombs','newgrange')
addt('vanished-landscapes','skara-brae')
addt('stories-proven-true','skara-brae knossos-labyrinth')
addt('human-sacrifice','tollund-man llullaillaco knossos-labyrinth')
addt('mummies','tollund-man')
addt('genetic-migrations','steppe-migration tarim-mummies polynesia-america-contact kennewick-man neanderthal-dna americas-peopling')
addt('ancestral-homelands','steppe-migration arkaim')
C.update({
'tuniit':'archaeology history myth-legend',
'sedna':'myth-legend religion',
'franklin-expedition':'history archaeology',
'mesa-verde':'archaeology history',
'taino-ocean-gourd':'myth-legend religion',
'taino-survival':'history science-cosmos',
'port-royal':'history catastrophes religion',
'haitian-zombies':'religion anomalies history',
'bimini-road':'lost-civilisations anomalies hoaxes',
'bermuda-triangle':'anomalies hoaxes',
'chupacabra':'myth-legend anomalies hoaxes',
})
addt('giants-and-little-people','tuniit')
addt('deep-oral-memory','tuniit franklin-expedition')
addt('genetic-migrations','tuniit taino-survival')
addt('disappearances','tuniit franklin-expedition mesa-verde bermuda-triangle')
addt('otherworld-visits','sedna')
addt('underground-worlds','sedna')
addt('altered-states','sedna haitian-zombies')
addt('stories-proven-true','franklin-expedition taino-survival')
addt('sea-mysteries','franklin-expedition bermuda-triangle bimini-road port-royal mary-celeste draupner-wave valentich-1978 giant-squid')
addt('rain-and-drought','mesa-verde')
addt('civilisation-collapses','mesa-verde taino-survival')
addt('ancestral-homelands','mesa-verde aztlan')
addt('flood-myths','taino-ocean-gourd')
addt('creation-myths','taino-ocean-gourd')
addt('changed-understanding','taino-survival franklin-expedition')
addt('sunken-cities','port-royal bimini-road')
addt('lost-continents','bimini-road')
addt('lost-civilisations','bimini-road')
addt('hoaxes-exposed','bimini-road bermuda-triangle chupacabra')
addt('cryptids','chupacabra')
addt('monster-panics','chupacabra popobawa')
C.update({
'bhimbetka':'archaeology history myth-legend',
'mehrgarh':'archaeology history science-cosmos',
'sarasvati-river':'myth-legend religion science-cosmos archaeology',
'rakhigarhi-genome':'archaeology history science-cosmos',
'patala':'myth-legend religion',
'sigiriya':'history archaeology',
'gwion-gwion':'archaeology history lost-civilisations',
'tycho-supernova':'science-cosmos history religion',
'eyam-plague':'history catastrophes religion',
'beast-of-gevaudan':'history myth-legend anomalies',
'lisbon-1755':'catastrophes history religion science-cosmos',
})
addt('changed-understanding','bhimbetka mehrgarh tycho-supernova gwion-gwion lisbon-1755')
addt('origins-of-writing','bhimbetka')
addt('ancient-technology','mehrgarh')
addt('vanished-landscapes','sarasvati-river')
addt('rain-and-drought','sarasvati-river')
addt('civilisation-collapses','sarasvati-river')
addt('knowledge-and-power','sarasvati-river rakhigarhi-genome')
addt('genetic-migrations','rakhigarhi-genome')
addt('serpent-beings','patala')
addt('underground-worlds','patala')
addt('hidden-kingdoms','patala')
addt('sacred-kingship','sigiriya')
addt('outsider-builder-claims','gwion-gwion')
addt('sky-omens','tycho-supernova sn-1054')
addt('ancient-astronomy','tycho-supernova')
addt('plagues-and-epidemics','eyam-plague black-death dancing-plague tanganyika-laughter')
addt('collective-experiences','eyam-plague beast-of-gevaudan')
addt('cryptids','beast-of-gevaudan')
addt('shapeshifters','beast-of-gevaudan')
addt('monster-panics','beast-of-gevaudan')
addt('divine-punishment','lisbon-1755 port-royal eyam-plague')
C.update({
'war-of-the-worlds-1938':'history aliens-ufo hoaxes',
'philadelphia-experiment':'hoaxes anomalies history',
'flatwoods-monster':'aliens-ufo anomalies',
'socorro-zamora':'aliens-ufo anomalies history',
'kecksburg-1965':'aliens-ufo anomalies',
'mothman':'anomalies myth-legend',
})
addt('collective-experiences','war-of-the-worlds-1938 mothman')
addt('monster-panics','war-of-the-worlds-1938 flatwoods-monster mothman')
addt('hoaxes-exposed','war-of-the-worlds-1938 philadelphia-experiment flatwoods-monster')
addt('sea-mysteries','philadelphia-experiment')
addt('disappearances','philadelphia-experiment')
addt('ufo-encounters','flatwoods-monster socorro-zamora kecksburg-1965')
addt('lost-evidence','kecksburg-1965')
addt('mysterious-lights','flatwoods-monster kecksburg-1965')
addt('cryptids','mothman')
addt('sky-omens','mothman')
# --- batch 10 part 1 (Africa)
C.update({
'jebel-sahaba':'archaeology history',
'garamantes':'history archaeology lost-civilisations',
'carthage-tophet':'archaeology religion history',
'akhenaten':'history religion archaeology',
'pharaohs-curse':'hoaxes anomalies archaeology',
'taung-child':'science-cosmos archaeology',
'san-rock-art':'archaeology religion myth-legend',
'dahomey-amazons':'history',
'nzinga':'history',
'nongqawuse':'history religion',
})
addt('changed-understanding','jebel-sahaba taung-child carthage-tophet')
addt('human-origins','taung-child')
addt('civilisation-collapses','garamantes')
addt('rain-and-drought','garamantes san-rock-art')
addt('vanished-landscapes','garamantes jebel-sahaba')
addt('human-sacrifice','carthage-tophet')
addt('knowledge-and-power','akhenaten')
addt('lost-evidence','akhenaten')
addt('sacred-kingship','akhenaten nzinga')
addt('outsider-builder-claims','akhenaten')
addt('hidden-tombs','pharaohs-curse')
addt('mummies','pharaohs-curse akhenaten')
addt('hoaxes-exposed','pharaohs-curse')
addt('altered-states','san-rock-art')
addt('shapeshifters','san-rock-art')
addt('warrior-women','dahomey-amazons nzinga scythian-amazons')
addt('returning-saviours','nongqawuse')
addt('millenarian-movements','nongqawuse john-frum maya-2012')
addt('rejected-pioneers','taung-child wegener ediacaran-biota')
addt('giant-birds','taung-child haasts-eagle thunderbird')
# --- batch 10 part 2 (Mesoamerica, Native North America)
C.update({
'cholula':'archaeology myth-legend history',
'tenochtitlan-founding':'myth-legend history',
'la-llorona':'myth-legend anomalies',
'spiro-mounds':'archaeology history',
'skinwalker':'myth-legend anomalies aliens-ufo',
'ghost-dance':'history religion',
'white-sands-footprints':'archaeology science-cosmos',
'piasa':'myth-legend archaeology',
})
addt('giant-monuments','cholula')
addt('giants-and-little-people','cholula')
addt('flood-myths','cholula')
addt('divine-punishment','cholula')
addt('ancestral-homelands','tenochtitlan-founding aztlan')
addt('sky-omens','la-llorona ghost-dance')
addt('strange-sounds','la-llorona')
addt('lost-evidence','spiro-mounds')
addt('hidden-tombs','spiro-mounds')
addt('serpent-beings','spiro-mounds piasa tenochtitlan-founding')
addt('shapeshifters','skinwalker')
addt('ufo-encounters','skinwalker')
addt('mysterious-lights','skinwalker')
addt('returning-saviours','ghost-dance')
addt('millenarian-movements','ghost-dance')
addt('human-origins','white-sands-footprints')
addt('changed-understanding','white-sands-footprints')
addt('genetic-migrations','white-sands-footprints')
addt('giant-birds','piasa')
addt('cryptids','piasa')
# --- batch 10 part 3 (Eastern Europe, Slavic world, medieval Islamic world)
C.update({
'tartaria-tablets':'archaeology lost-civilisations anomalies',
'cucuteni-trypillia':'archaeology lost-civilisations history',
'kitezh':'myth-legend religion lost-civilisations',
'baba-yaga':'myth-legend',
'arnold-paole':'history anomalies myth-legend',
'anna-anderson':'history hoaxes',
'house-of-wisdom':'history science-cosmos',
'ibn-fadlan':'history religion',
'seven-sleepers':'myth-legend religion',
'roc-elephant-bird':'myth-legend science-cosmos',
})
addt('origins-of-writing','tartaria-tablets')
addt('changed-understanding','tartaria-tablets cucuteni-trypillia')
addt('lost-civilisations','cucuteni-trypillia tartaria-tablets')
addt('civilisation-collapses','cucuteni-trypillia')
addt('sunken-cities','kitezh')
addt('hidden-kingdoms','kitezh')
addt('strange-sounds','kitezh')
addt('shapeshifters','baba-yaga')
addt('otherworld-visits','baba-yaga')
addt('monster-panics','arnold-paole')
addt('plagues-and-epidemics','arnold-paole')
addt('impostors-and-lost-heirs','anna-anderson')
addt('disappearances','anna-anderson')
addt('knowledge-and-power','house-of-wisdom')
addt('lost-evidence','house-of-wisdom library-alexandria')
addt('human-sacrifice','ibn-fadlan')
addt('ocean-voyagers','ibn-fadlan')
addt('time-slips','seven-sleepers urashima-taro oisin')
addt('otherworld-visits','seven-sleepers')
addt('giant-birds','roc-elephant-bird')
addt('dragons-and-fossils','roc-elephant-bird')
addt('stories-proven-true','roc-elephant-bird')
addt('mass-extinctions','roc-elephant-bird')
# --- batch 10 part 4 (Australia, 19th-century anomalies, history of science)
C.update({
'wolfe-creek':'science-cosmos catastrophes myth-legend',
'mahogany-ship':'history anomalies',
'great-moon-hoax':'hoaxes aliens-ufo science-cosmos',
'mystery-airships':'aliens-ufo anomalies hoaxes',
'fox-sisters':'hoaxes religion anomalies',
'semmelweis':'science-cosmos history',
'martian-canals':'science-cosmos aliens-ufo',
'n-rays':'science-cosmos hoaxes',
'krakatoa-1883':'catastrophes science-cosmos history',
'devils-footprints':'anomalies',
'halley-1910':'science-cosmos history catastrophes',
'kaspar-hauser':'history anomalies',
})
addt('cosmic-impacts','wolfe-creek')
addt('deep-oral-memory','wolfe-creek')
addt('serpent-beings','wolfe-creek')
addt('sky-omens','wolfe-creek halley-1910')
addt('sea-mysteries','mahogany-ship')
addt('lost-evidence','mahogany-ship')
addt('ocean-voyagers','mahogany-ship')
addt('hoaxes-exposed','great-moon-hoax fox-sisters mystery-airships n-rays')
addt('sky-beings','great-moon-hoax')
addt('ufo-encounters','mystery-airships')
addt('mysterious-lights','mystery-airships')
addt('collective-experiences','mystery-airships halley-1910 devils-footprints')
addt('strange-sounds','fox-sisters krakatoa-1883')
addt('rejected-pioneers','semmelweis')
addt('plagues-and-epidemics','semmelweis')
addt('changed-understanding','semmelweis martian-canals')
addt('seeing-what-we-expect','martian-canals n-rays mystery-airships devils-footprints great-moon-hoax')
addt('volcanoes-and-memory','krakatoa-1883')
addt('impostors-and-lost-heirs','kaspar-hauser')
addt('disappearances','kaspar-hauser')
# --- batch 11 part 1 (Iran/Persia, Korea)
C.update({
'zarathustra':'religion history myth-legend',
'jamshid-var':'myth-legend religion catastrophes',
'shahr-e-sukhteh':'archaeology history lost-civilisations',
'behistun':'history archaeology',
'cyrus-cylinder':'history archaeology religion',
'cambyses-army':'history anomalies catastrophes',
'qanats':'history archaeology',
'alamut-assassins':'history myth-legend religion',
'jikji':'history',
'egg-born-kings':'myth-legend history',
})
addt('creation-myths','zarathustra')
addt('world-ages-and-resets','zarathustra jamshid-var')
addt('returning-saviours','zarathustra')
addt('flood-myths','jamshid-var')
addt('ancestral-homelands','jamshid-var')
addt('lost-civilisations','shahr-e-sukhteh')
addt('ancient-technology','shahr-e-sukhteh qanats')
addt('origins-of-writing','behistun')
addt('changed-understanding','behistun cyrus-cylinder')
addt('impostors-and-lost-heirs','behistun')
addt('sacred-kingship','behistun cyrus-cylinder egg-born-kings')
addt('knowledge-and-power','cyrus-cylinder jikji alamut-assassins')
addt('disappearances','cambyses-army')
addt('lost-evidence','cambyses-army alamut-assassins')
addt('water-engineering','qanats garamantes budj-bim angkor')
addt('secret-societies','alamut-assassins nine-unknown-men')
addt('altered-states','alamut-assassins')
addt('born-from-eggs','egg-born-kings pangu')
addt('sky-beings','egg-born-kings')
# --- batch 11 part 2 (Korea, Japan, Horn of Africa, Madagascar)
C.update({
'turtle-ships':'history anomalies',
'himiko-yamatai':'history archaeology myth-legend',
'kitsune-tamamo':'myth-legend religion',
'takeuchi-documents':'hoaxes religion',
'tsunami-stones':'history catastrophes',
'namazu':'myth-legend catastrophes',
'lucy':'science-cosmos archaeology',
'laas-geel':'archaeology',
'madagascar-settlement':'history science-cosmos archaeology',
'vazimba-kalanoro':'myth-legend anomalies',
})
addt('ancient-technology','turtle-ships')
addt('lost-evidence','turtle-ships')
addt('hidden-kingdoms','himiko-yamatai')
addt('sacred-kingship','himiko-yamatai')
addt('hidden-tombs','himiko-yamatai')
addt('human-sacrifice','himiko-yamatai')
addt('shapeshifters','kitsune-tamamo')
addt('petrified-beings','kitsune-tamamo')
addt('volcanoes-and-memory','kitsune-tamamo')
addt('forged-documents','takeuchi-documents kensington-runestone')
addt('hoaxes-exposed','takeuchi-documents')
addt('outsider-builder-claims','takeuchi-documents')
addt('earthquake-lore','tsunami-stones namazu cascadia-1700 lisbon-1755 port-royal')
addt('deep-oral-memory','tsunami-stones')
addt('stories-proven-true','tsunami-stones')
addt('serpent-beings','namazu')
addt('millenarian-movements','namazu')
addt('human-origins','lucy')
addt('changed-understanding','lucy madagascar-settlement')
addt('rain-and-drought','laas-geel')
addt('ocean-voyagers','madagascar-settlement')
addt('genetic-migrations','madagascar-settlement')
addt('mass-extinctions','madagascar-settlement')
addt('giants-and-little-people','vazimba-kalanoro')
addt('cryptids','vazimba-kalanoro')
addt('ancestral-homelands','vazimba-kalanoro')
# --- batch 11 part 3 (Balkans, Egypt, Greco-Roman, Anglo-Saxon/Norse)
C.update({
'lepenski-vir':'archaeology science-cosmos',
'saqqara-bird':'archaeology anomalies',
'helicopter-hieroglyphs':'anomalies hoaxes archaeology',
'hatshepsut':'history archaeology',
'pompeii':'history catastrophes archaeology science-cosmos',
'eleusinian-mysteries':'religion myth-legend',
'sutton-hoo':'archaeology history',
'berserkers':'history myth-legend',
'uffington-white-horse':'archaeology myth-legend',
'ulfberht':'archaeology history science-cosmos',
})
addt('genetic-migrations','lepenski-vir')
addt('changed-understanding','lepenski-vir pompeii sutton-hoo uffington-white-horse')
addt('pareidolia','helicopter-hieroglyphs martian-canals yonaguni baltic-anomaly')
addt('ancient-flight','saqqara-bird helicopter-hieroglyphs vimanas')
addt('ancient-technology','saqqara-bird ulfberht')
addt('outsider-builder-claims','helicopter-hieroglyphs')
addt('hoaxes-exposed','helicopter-hieroglyphs')
addt('erased-from-history','hatshepsut akhenaten')
addt('warrior-women','hatshepsut')
addt('sacred-kingship','hatshepsut sutton-hoo')
addt('mummies','hatshepsut')
addt('volcanoes-and-memory','pompeii')
addt('earthquake-lore','pompeii')
addt('seeing-what-we-expect','pompeii helicopter-hieroglyphs')
addt('lost-evidence','pompeii')
addt('altered-states','eleusinian-mysteries berserkers')
addt('secret-societies','eleusinian-mysteries')
addt('otherworld-visits','eleusinian-mysteries')
addt('hidden-tombs','sutton-hoo')
addt('lost-treasures','sutton-hoo')
addt('rejected-pioneers','sutton-hoo')
addt('shapeshifters','berserkers')
addt('giant-monuments','uffington-white-horse nazca-lines')
addt('deep-oral-memory','uffington-white-horse')
addt('knowledge-and-power','ulfberht')
# --- batch 11 part 4 (20th-21st c. anomalies, hoaxes and science)
C.update({
'battle-of-la-1942':'aliens-ufo anomalies history',
'eddington-1919':'science-cosmos history',
'face-on-mars':'aliens-ufo anomalies science-cosmos',
'black-knight-satellite':'aliens-ufo hoaxes science-cosmos',
'belmez-faces':'anomalies hoaxes',
'hitler-diaries':'hoaxes history',
'alien-autopsy':'aliens-ufo hoaxes',
'alh84001':'science-cosmos anomalies',
'richat-structure':'science-cosmos lost-civilisations',
'havana-syndrome':'anomalies history science-cosmos',
})
addt('ufo-encounters','battle-of-la-1942 face-on-mars black-knight-satellite alien-autopsy')
addt('collective-experiences','battle-of-la-1942 havana-syndrome')
addt('seeing-what-we-expect','battle-of-la-1942 eddington-1919 face-on-mars belmez-faces')
addt('changed-understanding','eddington-1919 alh84001')
addt('sky-omens','eddington-1919')
addt('pareidolia','face-on-mars belmez-faces richat-structure')
addt('lost-civilisations','face-on-mars richat-structure')
addt('modern-legends','black-knight-satellite alien-autopsy battle-of-la-1942 havana-syndrome')
addt('hoaxes-exposed','black-knight-satellite belmez-faces hitler-diaries alien-autopsy cottingley-fairies piltdown')
addt('forged-documents','hitler-diaries')
addt('life-beyond-earth','alh84001 face-on-mars martian-canals wow-signal')
addt('lost-continents','richat-structure atlantis')
addt('strange-sounds','havana-syndrome')
addt('monster-panics','havana-syndrome')
# --- batch 12 part 1 (Celtic Ireland, Britain and Brittany)
C.update({
'tuatha-de-danann':'myth-legend religion aliens-ufo',
'brendan-voyage':'myth-legend history religion',
'hy-brasil':'myth-legend anomalies',
'gundestrup-cauldron':'archaeology religion',
'ogham':'history archaeology hoaxes',
'giants-causeway':'science-cosmos myth-legend',
'druids':'history religion hoaxes',
'selkies':'myth-legend',
'cantre-gwaelod':'myth-legend catastrophes',
'ys':'myth-legend catastrophes',
})
addt('phantom-islands','hy-brasil brendan-voyage atlantis kumari-kandam lemuria-mu')
addt('otherworld-visits','tuatha-de-danann hy-brasil brendan-voyage')
addt('hidden-kingdoms','tuatha-de-danann hy-brasil')
addt('underground-worlds','tuatha-de-danann')
addt('giants-and-little-people','tuatha-de-danann giants-causeway')
addt('ancestral-homelands','tuatha-de-danann')
addt('sky-beings','tuatha-de-danann')
addt('ocean-voyagers','brendan-voyage')
addt('sea-mysteries','brendan-voyage hy-brasil selkies')
addt('human-sacrifice','gundestrup-cauldron druids')
addt('shapeshifters','gundestrup-cauldron selkies')
addt('serpent-beings','gundestrup-cauldron')
addt('origins-of-writing','ogham')
addt('outsider-builder-claims','ogham')
addt('seeing-what-we-expect','ogham giants-causeway')
addt('petrified-beings','giants-causeway')
addt('forged-documents','druids')
addt('secret-societies','druids')
addt('changed-understanding','druids giants-causeway')
addt('sunken-cities','cantre-gwaelod ys')
addt('vanished-landscapes','cantre-gwaelod ys')
addt('deep-oral-memory','cantre-gwaelod')
addt('flood-myths','cantre-gwaelod ys')
addt('divine-punishment','ys cantre-gwaelod')
addt('strange-sounds','cantre-gwaelod ys')
# --- batch 12 part 2 (Baltic/Finnic world, Armenia and Georgia)
C.update({
'kaali-crater':'science-cosmos catastrophes myth-legend archaeology',
'sampo':'myth-legend',
'lithuania-last-pagans':'history religion',
'sami-drums':'history religion',
'amber-road':'history archaeology myth-legend',
'areni-1':'archaeology history',
'zorats-karer':'archaeology science-cosmos anomalies',
'amirani':'myth-legend religion',
'golden-fleece':'myth-legend history',
'vishap-stones':'archaeology religion myth-legend',
})
addt('suppressed-beliefs','sami-drums lithuania-last-pagans druids')
addt('trade-networks','amber-road golden-fleece kilwa zheng-he mansa-musa shahr-e-sukhteh punt srivijaya rai-stones')
addt('sleeping-heroes','amirani')
addt('cosmic-impacts','kaali-crater')
addt('sky-omens','kaali-crater')
addt('deep-oral-memory','kaali-crater amirani')
addt('ancient-astronomy','zorats-karer sampo')
addt('giant-monuments','zorats-karer vishap-stones')
addt('serpent-beings','vishap-stones')
addt('water-engineering','vishap-stones')
addt('rain-and-drought','vishap-stones')
addt('creation-myths','sampo')
addt('lost-treasures','sampo golden-fleece')
addt('knowledge-and-power','sampo amirani')
addt('altered-states','sami-drums')
addt('sacred-relics','sami-drums')
addt('ocean-voyagers','golden-fleece')
addt('stories-proven-true','golden-fleece kaali-crater')
addt('changed-understanding','areni-1')
addt('seeing-what-we-expect','zorats-karer')
addt('outsider-builder-claims','zorats-karer')
addt('divine-punishment','amirani amber-road')
addt('sleeping-heroes','arthur seven-sleepers kitezh')
addt('suppressed-beliefs','ghost-dance')
# --- batch 12 part 3 (Siberia, Mongolia, Tibet; West and Central Africa; the Andes)
C.update({
'shigir-idol':'archaeology history anomalies',
'deer-stones':'archaeology history religion',
'king-gesar':'myth-legend religion',
'denisovan-tibet':'science-cosmos archaeology history',
'terma-tibet':'religion myth-legend',
'kimpa-vita':'history religion',
'senegambian-circles':'archaeology history',
'lake-bosumtwi':'science-cosmos catastrophes myth-legend religion',
'nsibidi':'history archaeology',
'titicaca-offerings':'archaeology religion myth-legend',
})
addt('hunter-gatherer-monuments','shigir-idol gobekli-tepe lepenski-vir jericho-tower')
addt('hidden-scriptures','terma-tibet dead-sea-scrolls copper-scroll enoch')
addt('visionary-women','kimpa-vita nongqawuse delphi-oracle miracle-of-sun')
addt('stone-circles','senegambian-circles stonehenge carnac nabta-playa zorats-karer')
addt('changed-understanding','shigir-idol denisovan-tibet')
addt('seeing-what-we-expect','shigir-idol')
addt('sleeping-heroes','king-gesar')
addt('hidden-kingdoms','king-gesar terma-tibet')
addt('human-origins','denisovan-tibet')
addt('genetic-migrations','denisovan-tibet')
addt('giants-and-little-people','denisovan-tibet')
addt('lost-treasures','terma-tibet titicaca-offerings')
addt('forged-documents','terma-tibet')
addt('millenarian-movements','kimpa-vita')
addt('suppressed-beliefs','kimpa-vita')
addt('giant-monuments','deer-stones senegambian-circles')
addt('hidden-tombs','deer-stones senegambian-circles')
addt('sacred-kingship','deer-stones king-gesar')
addt('altered-states','deer-stones')
addt('cosmic-impacts','lake-bosumtwi')
addt('stories-proven-true','lake-bosumtwi titicaca-offerings')
addt('origins-of-writing','nsibidi')
addt('secret-societies','nsibidi')
addt('sunken-cities','titicaca-offerings')
addt('flood-myths','titicaca-offerings')
addt('human-sacrifice','titicaca-offerings')
addt('outsider-builder-claims','senegambian-circles')
# --- batch 12 part 4 (Byzantium, Renaissance Europe, Japan, Indian Ocean/Pacific, deep time)
C.update({
'greek-fire':'history anomalies',
'justinian-plague':'history catastrophes science-cosmos',
'marble-emperor':'myth-legend history',
'donation-of-constantine':'history hoaxes religion',
'john-dee-enochian':'history religion anomalies',
'dodo':'history science-cosmos',
'miyake-774':'science-cosmos catastrophes anomalies history',
'hidden-christians-japan':'history religion',
'henderson-island':'history archaeology lost-civilisations',
'kap-kobenhavn-edna':'science-cosmos',
})
addt('ancient-technology','greek-fire')
addt('lost-evidence','greek-fire')
addt('knowledge-and-power','greek-fire john-dee-enochian donation-of-constantine')
addt('plagues-and-epidemics','justinian-plague')
addt('divine-punishment','justinian-plague')
addt('volcanoes-and-memory','justinian-plague')
addt('sleeping-heroes','marble-emperor')
addt('returning-saviours','marble-emperor')
addt('forged-documents','donation-of-constantine')
addt('hoaxes-exposed','donation-of-constantine')
addt('sky-beings','john-dee-enochian')
addt('altered-states','john-dee-enochian')
addt('hidden-scriptures','john-dee-enochian')
addt('mass-extinctions','dodo')
addt('changed-understanding','dodo kap-kobenhavn-edna miyake-774')
addt('stories-proven-true','dodo miyake-774')
addt('sky-omens','miyake-774')
addt('cosmic-impacts','miyake-774')
addt('suppressed-beliefs','hidden-christians-japan')
addt('millenarian-movements','hidden-christians-japan')
addt('civilisation-collapses','henderson-island')
addt('disappearances','henderson-island')
addt('ocean-voyagers','henderson-island')
addt('trade-networks','henderson-island')
addt('vanished-landscapes','kap-kobenhavn-edna')
addt('lost-continents','kap-kobenhavn-edna')
addt('space-weather','miyake-774 carrington-event')
addt('vanished-species','dodo kap-kobenhavn-edna haasts-eagle roc-elephant-bird')
# --- batch 13 (2026-10-25): ancient Near East, apocrypha and medieval Europe, Enlightenment and 20th-century science,
# Southern Africa, Indonesia/Philippines, Polynesia, Amazonia, North American Plains, deep-time geophysics
C.update({
'enuma-elish':'myth-legend religion',
'sargon-akkad':'history archaeology myth-legend',
'hattusa-hittites':'history archaeology',
'ugarit-baal':'history archaeology religion myth-legend',
'necho-circumnavigation':'history anomalies',
'ashurbanipal-library':'history archaeology religion',
'hanging-gardens':'history archaeology anomalies',
'ebla-tablets':'history archaeology religion',
'descent-of-inanna':'myth-legend religion',
'apkallu-oannes':'myth-legend religion aliens-ufo lost-civilisations',
'nag-hammadi':'religion history archaeology',
'gospel-of-judas':'religion history',
'gospel-jesus-wife':'religion hoaxes',
'knights-templar':'history religion',
'holy-grail':'myth-legend religion hoaxes',
'pope-joan':'myth-legend religion history',
'childrens-crusade':'history religion myth-legend',
'joan-of-arc':'history religion anomalies',
'wild-hunt':'myth-legend anomalies',
'cathars':'history religion',
'mechanical-turk':'hoaxes history',
'mesmer':'history science-cosmos hoaxes',
'spring-heeled-jack':'anomalies history myth-legend',
'missoula-floods':'science-cosmos catastrophes',
'trinity-1945':'history science-cosmos',
'dna-photo-51':'science-cosmos history',
'cmb-1965':'science-cosmos',
'pulsar-lgm1':'science-cosmos aliens-ufo',
'voyager-golden-record':'science-cosmos aliens-ufo history',
'laschamp-excursion':'science-cosmos catastrophes',
'unkulunkulu':'myth-legend religion',
'shaka-zulu':'history',
'nyai-roro-kidul':'myth-legend religion',
'majapahit':'history',
'ifugao-terraces':'history archaeology',
'tangata-manu':'history archaeology religion',
'hokulea-1976':'history science-cosmos',
'terra-preta':'archaeology science-cosmos lost-civilisations',
'fawcett-z':'history lost-civilisations anomalies',
'bighorn-medicine-wheel':'archaeology science-cosmos religion',
})
# new threads (10)
addt('abandoned-babies','sargon-akkad exodus rome-founding')
addt('civilising-teachers','apkallu-oannes quetzalcoatl viracocha enoch')
addt('rediscovered-civilisations','hattusa-hittites ugarit-baal ebla-tablets troy wilusa knossos-labyrinth')
addt('lost-libraries','ashurbanipal-library library-alexandria house-of-wisdom timbuktu-manuscripts nag-hammadi dead-sea-scrolls ebla-tablets')
addt('holy-wars','childrens-crusade cathars knights-templar joan-of-arc')
addt('sacred-vessels','holy-grail gundestrup-cauldron ark-covenant')
addt('accidental-discoveries','cmb-1965 pulsar-lgm1 nag-hammadi dead-sea-scrolls ugarit-baal')
addt('contact-attempts','voyager-golden-record pulsar-lgm1 wow-signal fermi-paradox')
addt('water-spirits','nyai-roro-kidul mami-wata selkies ningyo-mermaids')
addt('tested-by-experiment','hokulea-1976 mesmer brendan-voyage')
# existing threads
addt('creation-myths','enuma-elish unkulunkulu')
addt('serpent-beings','enuma-elish ugarit-baal')
addt('world-ages-and-resets','enuma-elish')
addt('sky-beings','enuma-elish apkallu-oannes')
addt('sacred-kingship','sargon-akkad majapahit nyai-roro-kidul shaka-zulu tangata-manu')
addt('changed-understanding','hattusa-hittites ashurbanipal-library missoula-floods cmb-1965 ifugao-terraces shaka-zulu terra-preta laschamp-excursion')
addt('civilisation-collapses','hattusa-hittites ugarit-baal majapahit')
addt('origins-of-writing','ugarit-baal ebla-tablets')
addt('ocean-voyagers','necho-circumnavigation hokulea-1976')
addt('stories-proven-true','necho-circumnavigation missoula-floods hokulea-1976')
addt('flood-myths','ashurbanipal-library apkallu-oannes')
addt('knowledge-and-power','ashurbanipal-library ebla-tablets nag-hammadi trinity-1945 shaka-zulu')
addt('lost-evidence','hanging-gardens nag-hammadi')
addt('giant-monuments','hanging-gardens ifugao-terraces')
addt('water-engineering','hanging-gardens ifugao-terraces')
addt('seeing-what-we-expect','ebla-tablets mechanical-turk mesmer gospel-jesus-wife')
addt('otherworld-visits','descent-of-inanna wild-hunt')
addt('underground-worlds','descent-of-inanna')
addt('lost-civilisations','apkallu-oannes terra-preta fawcett-z')
addt('ancient-astronomy','bighorn-medicine-wheel')
addt('stone-circles','bighorn-medicine-wheel')
addt('hidden-scriptures','nag-hammadi gospel-of-judas')
addt('suppressed-beliefs','nag-hammadi cathars knights-templar')
addt('forged-documents','gospel-jesus-wife holy-grail')
addt('hoaxes-exposed','gospel-jesus-wife mechanical-turk pope-joan')
addt('secret-societies','knights-templar holy-grail')
addt('lost-treasures','knights-templar cathars')
addt('sacred-relics','holy-grail')
addt('erased-from-history','pope-joan dna-photo-51 pulsar-lgm1')
addt('disappearances','childrens-crusade fawcett-z')
addt('collective-experiences','childrens-crusade wild-hunt spring-heeled-jack')
addt('millenarian-movements','childrens-crusade')
addt('visionary-women','joan-of-arc')
addt('altered-states','joan-of-arc mesmer')
addt('impostors-and-lost-heirs','joan-of-arc')
addt('warrior-women','joan-of-arc')
addt('sky-omens','wild-hunt')
addt('monster-panics','spring-heeled-jack')
addt('modern-legends','spring-heeled-jack')
addt('rejected-pioneers','missoula-floods')
addt('vanished-landscapes','missoula-floods')
addt('cosmic-impacts','missoula-floods')
addt('ancient-technology','trinity-1945')
addt('life-beyond-earth','pulsar-lgm1 voyager-golden-record')
addt('space-weather','laschamp-excursion')
addt('vanished-species','laschamp-excursion')
addt('mass-extinctions','laschamp-excursion')
addt('deep-oral-memory','unkulunkulu')
addt('born-from-eggs','tangata-manu')
addt('hidden-kingdoms','fawcett-z')
addt('trade-networks','majapahit')
addt('genetic-migrations','hokulea-1976')
addt('mysterious-lights','spring-heeled-jack')
# --- batch 14 (2026-10-26): Vedic/classical India, dynastic China, Arabia, Ottoman world, Nordic lands,
# Cold War and space age, UFO cases, cryptids, recent science
C.update({
'rigveda-aryan-debate':'history religion archaeology','mahabharata-kurukshetra':'myth-legend religion history aliens-ufo',
'ashoka-edicts':'history archaeology religion','nalanda':'history archaeology religion','samudra-manthan':'myth-legend religion',
'lothal-dockyard':'archaeology history','bakhshali-zero':'history science-cosmos','soma-drink':'religion myth-legend history',
'kerala-red-rain':'anomalies science-cosmos aliens-ufo','konark-sun-temple':'history archaeology religion science-cosmos'})
addt('deep-oral-memory','rigveda-aryan-debate')
addt('ancestral-homelands','rigveda-aryan-debate')
addt('genetic-migrations','rigveda-aryan-debate')
addt('knowledge-and-power','rigveda-aryan-debate ashoka-edicts nalanda')
addt('ancient-technology','mahabharata-kurukshetra konark-sun-temple lothal-dockyard')
addt('holy-wars','mahabharata-kurukshetra')
addt('world-ages-and-resets','mahabharata-kurukshetra')
addt('ancient-flight','mahabharata-kurukshetra')
addt('erased-from-history','ashoka-edicts')
addt('rediscovered-civilisations','ashoka-edicts')
addt('decipherments','ashoka-edicts behistun maya-script harappan-script rongorongo ugarit-baal ogham khipu')
addt('secret-societies','ashoka-edicts')
addt('sacred-kingship','ashoka-edicts')
addt('lost-libraries','nalanda')
addt('civilisation-collapses','nalanda')
addt('serpent-beings','samudra-manthan')
addt('creation-myths','samudra-manthan')
addt('sky-omens','samudra-manthan kerala-red-rain')
addt('elixirs-of-immortality','samudra-manthan soma-drink gilgamesh xu-fu holy-grail jamshid-var')
addt('water-engineering','lothal-dockyard')
addt('trade-networks','lothal-dockyard')
addt('ocean-voyagers','lothal-dockyard')
addt('changed-understanding','bakhshali-zero')
addt('accidental-discoveries','bakhshali-zero')
addt('altered-states','soma-drink')
addt('life-beyond-earth','kerala-red-rain')
addt('seeing-what-we-expect','kerala-red-rain')
addt('ancient-astronomy','konark-sun-temple')
addt('giant-monuments','konark-sun-temple')
addt('sun-cults','konark-sun-temple newgrange chichen-equinox akhenaten bighorn-medicine-wheel nebra-sky-disc')
C.update({
'fu-hao':'history archaeology','zhang-heng-seismoscope':'history science-cosmos','taiping-rebellion':'history religion',
'yellow-emperor':'myth-legend history','xuanzang-journey':'history religion archaeology','dunhuang-library-cave':'history archaeology religion',
'hongshan-jade-dragon':'archaeology myth-legend','great-wall':'history archaeology','kaifeng-jews':'history religion',
'hanging-coffins':'archaeology history anomalies'})
addt('warrior-women','fu-hao')
addt('hidden-tombs','fu-hao hanging-coffins')
addt('human-sacrifice','fu-hao')
addt('visionary-women','fu-hao')
addt('ancient-technology','zhang-heng-seismoscope')
addt('earthquake-lore','zhang-heng-seismoscope')
addt('lost-evidence','zhang-heng-seismoscope')
addt('millenarian-movements','taiping-rebellion')
addt('altered-states','taiping-rebellion')
addt('holy-wars','taiping-rebellion')
addt('civilising-teachers','yellow-emperor')
addt('sacred-kingship','yellow-emperor')
addt('sky-beings','yellow-emperor')
addt('elixirs-of-immortality','yellow-emperor')
addt('stories-proven-true','xuanzang-journey')
addt('silk-road','xuanzang-journey dunhuang-library-cave kaifeng-jews tarim-mummies ulugh-beg ibn-fadlan bmac')
addt('lost-libraries','dunhuang-library-cave')
addt('hidden-scriptures','dunhuang-library-cave')
addt('rediscovered-civilisations','dunhuang-library-cave')
addt('dragons-and-fossils','hongshan-jade-dragon')
addt('serpent-beings','hongshan-jade-dragon')
addt('giant-monuments','great-wall')
addt('modern-legends','great-wall')
addt('seeing-what-we-expect','great-wall')
addt('trade-networks','kaifeng-jews')
addt('suppressed-beliefs','kaifeng-jews')
addt('erased-from-history','hanging-coffins')
C.update({
'mustatils':'archaeology lost-civilisations','dilmun':'history archaeology myth-legend','marib-dam':'history archaeology religion catastrophes',
'hegra-thamud':'history archaeology religion','jinn':'myth-legend religion anomalies','hezarfen-flight':'history science-cosmos myth-legend',
'sabbatai-zevi':'history religion','huldufolk':'myth-legend anomalies','viking-sunstone':'history science-cosmos archaeology',
'trundholm-sun-chariot':'archaeology religion myth-legend'})
addt('hunter-gatherer-monuments','mustatils')
addt('rediscovered-civilisations','mustatils dilmun')
addt('vanished-landscapes','mustatils dilmun')
addt('giant-monuments','mustatils')
addt('trade-networks','dilmun marib-dam hegra-thamud')
addt('otherworld-visits','dilmun')
addt('flood-myths','dilmun')
addt('water-engineering','marib-dam hegra-thamud')
addt('divine-punishment','marib-dam hegra-thamud')
addt('civilisation-collapses','marib-dam')
addt('hidden-tombs','hegra-thamud')
addt('hidden-peoples','jinn huldufolk cottingley-fairies night-marchers')
addt('shapeshifters','jinn')
addt('altered-states','jinn')
addt('ancient-flight','hezarfen-flight')
addt('rejected-pioneers','hezarfen-flight')
addt('modern-legends','hezarfen-flight')
addt('millenarian-movements','sabbatai-zevi')
addt('returning-saviours','sabbatai-zevi')
addt('secret-societies','sabbatai-zevi')
addt('suppressed-beliefs','sabbatai-zevi')
addt('ocean-voyagers','viking-sunstone')
addt('ancient-technology','viking-sunstone')
addt('tested-by-experiment','viking-sunstone')
addt('sun-cults','trundholm-sun-chariot')
addt('ancient-astronomy','trundholm-sun-chariot')
C.update({
'sputnik-1957':'history science-cosmos','starfish-prime':'history science-cosmos catastrophes','malmstrom-1967':'aliens-ufo history anomalies',
'belgian-ufo-wave':'aliens-ufo anomalies hoaxes','jal-1628':'aliens-ufo anomalies','thylacine':'science-cosmos history anomalies',
'jersey-devil':'myth-legend anomalies hoaxes','mapinguari':'myth-legend anomalies science-cosmos','gw150914':'science-cosmos',
'venus-phosphine':'science-cosmos aliens-ufo'})
addt('space-race','sputnik-1957 moon-landing starfish-prime black-knight-satellite voyager-golden-record')
addt('cold-war-secrets','starfish-prime malmstrom-1967 vela-incident project-blue-book roswell kecksburg-1965 havana-syndrome trinity-1945')
addt('space-weather','starfish-prime')
addt('mysterious-lights','starfish-prime belgian-ufo-wave jal-1628 malmstrom-1967')
addt('ufo-encounters','malmstrom-1967 belgian-ufo-wave jal-1628')
addt('seeing-what-we-expect','belgian-ufo-wave jal-1628')
addt('collective-experiences','belgian-ufo-wave')
addt('hoaxes-exposed','belgian-ufo-wave')
addt('vanished-species','thylacine mapinguari')
addt('cryptids','thylacine jersey-devil mapinguari')
addt('monster-panics','jersey-devil')
addt('deep-oral-memory','mapinguari')
addt('changed-understanding','gw150914 venus-phosphine')
addt('life-beyond-earth','venus-phosphine')
addt('tested-by-experiment','gw150914')
# --- batch 15 part 1: Iberia and North Africa
C.update({
'sima-de-los-huesos':'science-cosmos archaeology','tartessos':'history archaeology lost-civilisations myth-legend','lady-of-elche':'archaeology hoaxes',
'santiago-compostela-tomb':'religion myth-legend history','abbas-ibn-firnas':'history science-cosmos','guanches':'history archaeology lost-civilisations',
'dihya-kahina':'history myth-legend religion','tin-hinan':'history archaeology myth-legend','taforalt':'archaeology science-cosmos',
'msoura-stone-circle':'archaeology myth-legend'})
addt('human-origins','sima-de-los-huesos taforalt')
addt('mummies','guanches tin-hinan')
addt('genetic-migrations','taforalt guanches')
addt('lost-continents','tartessos guanches')
addt('rediscovered-civilisations','tartessos')
addt('decipherments','tartessos')
addt('trade-networks','tartessos')
addt('forged-documents','lady-of-elche')
addt('hoaxes-exposed','guanches')
addt('outsider-builder-claims','guanches')
addt('sacred-relics','santiago-compostela-tomb')
addt('mysterious-lights','santiago-compostela-tomb')
addt('holy-wars','santiago-compostela-tomb dihya-kahina')
addt('ancient-flight','abbas-ibn-firnas')
addt('warrior-women','dihya-kahina')
addt('visionary-women','dihya-kahina tin-hinan')
addt('hidden-tombs','tin-hinan msoura-stone-circle')
addt('giants-and-little-people','msoura-stone-circle')
addt('dragons-and-fossils','msoura-stone-circle')
addt('stone-circles','msoura-stone-circle')
addt('ancestral-homelands','tin-hinan')
# --- batch 15 part 2: Australia, Melanesia, early hominins
C.update({
'murujuga-rock-art':'archaeology history','wurdi-youang':'archaeology science-cosmos','emu-in-the-sky':'myth-legend science-cosmos',
'kula-ring':'history','teouma-cemetery':'archaeology history','denisovans-papua':'science-cosmos archaeology',
'kongamato':'myth-legend anomalies','sahelanthropus-toumai':'science-cosmos archaeology','happisburgh-footprints':'science-cosmos archaeology',
'australopithecus-sediba':'science-cosmos archaeology'})
addt('vanished-species','murujuga-rock-art kongamato')
addt('deep-oral-memory','murujuga-rock-art emu-in-the-sky')
addt('vanished-landscapes','murujuga-rock-art happisburgh-footprints')
addt('ancient-astronomy','wurdi-youang emu-in-the-sky')
addt('stone-circles','wurdi-youang')
addt('hunter-gatherer-monuments','wurdi-youang')
addt('sky-omens','emu-in-the-sky')
addt('trade-networks','kula-ring')
addt('ocean-voyagers','kula-ring teouma-cemetery')
addt('genetic-migrations','teouma-cemetery denisovans-papua')
addt('human-origins','denisovans-papua sahelanthropus-toumai happisburgh-footprints australopithecus-sediba')
addt('changed-understanding','sahelanthropus-toumai australopithecus-sediba')
addt('lost-evidence','sahelanthropus-toumai happisburgh-footprints')
addt('accidental-discoveries','australopithecus-sediba teouma-cemetery')
addt('cryptids','kongamato')
addt('dragons-and-fossils','kongamato')
addt('giant-birds','kongamato')
# --- batch 15 part 3: Low Countries and Mughal India
C.update({
'hunebedden':'archaeology myth-legend','flying-dutchman':'myth-legend anomalies','st-elizabeth-flood-1421':'history catastrophes myth-legend',
'maastricht-mosasaurus':'science-cosmos history','ghent-just-judges':'history','van-meegeren-forgeries':'hoaxes history',
'akbar-ibadat-khana':'religion history','akbar-dumb-house':'history science-cosmos','taj-mahal-tejo-mahalaya':'hoaxes history',
'koh-i-noor-curse':'history myth-legend'})
addt('giants-and-little-people','hunebedden')
addt('outsider-builder-claims','hunebedden taj-mahal-tejo-mahalaya')
addt('giant-monuments','hunebedden')
addt('sea-mysteries','flying-dutchman')
addt('seeing-what-we-expect','flying-dutchman')
addt('sky-omens','flying-dutchman')
addt('flood-myths','st-elizabeth-flood-1421')
addt('vanished-landscapes','st-elizabeth-flood-1421')
addt('abandoned-babies','st-elizabeth-flood-1421')
addt('dragons-and-fossils','maastricht-mosasaurus')
addt('changed-understanding','maastricht-mosasaurus')
addt('vanished-species','maastricht-mosasaurus')
addt('lost-treasures','ghent-just-judges koh-i-noor-curse')
addt('disappearances','ghent-just-judges')
addt('forged-documents','van-meegeren-forgeries')
addt('hoaxes-exposed','van-meegeren-forgeries taj-mahal-tejo-mahalaya')
addt('suppressed-beliefs','akbar-ibadat-khana')
addt('knowledge-and-power','akbar-ibadat-khana akbar-dumb-house')
addt('tested-by-experiment','akbar-dumb-house')
addt('erased-from-history','taj-mahal-tejo-mahalaya')
addt('sacred-relics','koh-i-noor-curse')
# batch 15 part 4
C.update({
'oc-eo-funan':'history archaeology myth-legend lost-civilisations','bagan-pagan-kingdom':'history archaeology myth-legend religion catastrophes',
'aguada-fenix':'archaeology lost-civilisations','san-bartolo-murals':'archaeology myth-legend religion',
'uluburun-shipwreck':'archaeology history','tollense-battlefield':'archaeology history',
'pedra-furada':'archaeology anomalies','inga-stone':'archaeology anomalies lost-civilisations',
'hunga-tonga-2022':'catastrophes science-cosmos','3i-atlas':'science-cosmos aliens-ufo anomalies'})
addt('founding-ancestors','oc-eo-funan bagan-pagan-kingdom tin-hinan selkies scythian-amazons hawaiki')
addt('interstellar-visitors','3i-atlas oumuamua')
addt('first-americans','pedra-furada monte-verde clovis-first white-sands-footprints kennewick-man')
addt('bronze-age-world','uluburun-shipwreck tollense-battlefield bronze-collapse amber-road nebra-sky-disc tartessos troy wilusa thera')
addt('raised-in-isolation','akbar-dumb-house kaspar-hauser')
addt('serpent-beings','oc-eo-funan bagan-pagan-kingdom')
addt('sacred-kingship','oc-eo-funan bagan-pagan-kingdom san-bartolo-murals')
addt('trade-networks','oc-eo-funan uluburun-shipwreck')
addt('silk-road','oc-eo-funan')
addt('earthquake-lore','bagan-pagan-kingdom')
addt('giant-monuments','bagan-pagan-kingdom aguada-fenix')
addt('changed-understanding','aguada-fenix tollense-battlefield san-bartolo-murals pedra-furada')
addt('creation-myths','san-bartolo-murals')
addt('civilisation-collapses','uluburun-shipwreck tollense-battlefield')
addt('lost-evidence','pedra-furada')
addt('human-origins','pedra-furada')
addt('ancient-astronomy','inga-stone')
addt('decipherments','inga-stone')
addt('volcanoes-and-memory','hunga-tonga-2022')
addt('strange-sounds','hunga-tonga-2022')
addt('life-beyond-earth','3i-atlas')
addt('seeing-what-we-expect','3i-atlas')
# batch 16 part 1
C.update({
'etruscan-origins':'history archaeology','liber-linteus':'history archaeology religion','pyrgi-tablets':'history archaeology religion',
'phaistos-disc':'archaeology anomalies hoaxes','linear-a':'archaeology lost-civilisations','tutankhamun-tomb':'history archaeology anomalies',
'sea-peoples':'history archaeology catastrophes','nemi-ships':'history archaeology','talos-automaton':'myth-legend',
'herculaneum-papyri':'history archaeology catastrophes science-cosmos'})
addt('decipherments','liber-linteus pyrgi-tablets phaistos-disc linear-a herculaneum-papyri')
addt('genetic-migrations','etruscan-origins sea-peoples')
addt('ancestral-homelands','etruscan-origins sea-peoples')
addt('changed-understanding','etruscan-origins herculaneum-papyri')
addt('mummies','liber-linteus tutankhamun-tomb')
addt('bronze-age-world','sea-peoples phaistos-disc linear-a')
addt('civilisation-collapses','sea-peoples')
addt('hidden-tombs','tutankhamun-tomb')
addt('curses-and-hauntings','tutankhamun-tomb pharaohs-curse koh-i-noor-curse')
addt('automata-and-robots','talos-automaton mechanical-turk antikythera')
addt('ancient-technology','nemi-ships talos-automaton')
addt('lost-libraries','herculaneum-papyri library-alexandria')
addt('volcanoes-and-memory','herculaneum-papyri pompeii')
addt('lost-treasures','nemi-ships')
# batch 16 part 2
C.update({
'sungir-burials':'archaeology history','kostenki':'archaeology science-cosmos','rurik-varangians':'history myth-legend',
'tsar-bomba':'history science-cosmos','petrozavodsk-1977':'aliens-ufo anomalies','lake-vostok':'science-cosmos anomalies',
'qalupalik':'myth-legend','kushtaka':'myth-legend','raven-tradition':'myth-legend religion','ozette-village':'archaeology history catastrophes'})
addt('ice-age-burials','sungir-burials kostenki lake-mungo taforalt sima-de-los-huesos')
addt('genetic-migrations','sungir-burials kostenki')
addt('human-origins','kostenki')
addt('founding-ancestors','rurik-varangians')
addt('cold-war-secrets','tsar-bomba petrozavodsk-1977')
addt('space-race','petrozavodsk-1977')
addt('seeing-what-we-expect','petrozavodsk-1977')
addt('mysterious-lights','petrozavodsk-1977')
addt('life-beyond-earth','lake-vostok')
addt('underground-worlds','lake-vostok')
addt('water-spirits','qalupalik kushtaka')
addt('shapeshifters','kushtaka raven-tradition')
addt('creation-myths','raven-tradition')
addt('stories-proven-true','ozette-village')
addt('vanished-landscapes','ozette-village')
# batch 16 part 3
C.update({
'sannai-maruyama':'archaeology history','kamikaze-typhoons':'history catastrophes archaeology religion','masakado-curse':'myth-legend history anomalies',
'tsuchinoko':'myth-legend anomalies','kappa':'myth-legend','bonampak-murals':'archaeology history','mesoamerican-ballgame':'history archaeology religion myth-legend',
'huey-tzompantli':'archaeology history religion','codex-zouche-nuttall':'history myth-legend','hachiko-statue':'history'})
addt('hunter-gatherer-monuments','sannai-maruyama gobekli-tepe')
addt('changed-understanding','sannai-maruyama bonampak-murals')
addt('storms-that-changed-history','kamikaze-typhoons st-elizabeth-flood-1421 volcanic-winter-536')
addt('divine-punishment','kamikaze-typhoons')
addt('curses-and-hauntings','masakado-curse')
addt('sleeping-heroes','masakado-curse')
addt('cryptids','tsuchinoko kappa')
addt('water-spirits','kappa')
addt('mummies','kappa')
addt('human-sacrifice','mesoamerican-ballgame huey-tzompantli carthage-tophet')
addt('otherworld-visits','mesoamerican-ballgame')
addt('stories-proven-true','huey-tzompantli hachiko-statue')
addt('lost-libraries','codex-zouche-nuttall')
addt('sacred-kingship','codex-zouche-nuttall')
# batch 16 part 4
C.update({
'lubbock-lights':'aliens-ufo anomalies','washington-1952':'aliens-ufo anomalies history','condon-report':'aliens-ufo history science-cosmos',
'majestic-12':'aliens-ufo hoaxes','ummo-affair':'aliens-ufo hoaxes','clever-hans':'hoaxes science-cosmos anomalies',
'sokal-affair':'hoaxes history','archaeoraptor':'hoaxes science-cosmos','tully-monster':'science-cosmos anomalies','betz-sphere':'anomalies aliens-ufo hoaxes'})
addt('official-ufo-investigations','lubbock-lights washington-1952 condon-report project-blue-book aaro-2024 uap-hearing-2023 majestic-12 belgian-ufo-wave')
addt('ufo-encounters','lubbock-lights washington-1952')
addt('mysterious-lights','lubbock-lights washington-1952')
addt('seeing-what-we-expect','lubbock-lights washington-1952 clever-hans')
addt('cold-war-secrets','washington-1952 majestic-12')
addt('forged-documents','majestic-12 ummo-affair')
addt('hoaxes-exposed','majestic-12 ummo-affair sokal-affair archaeoraptor clever-hans')
addt('contact-attempts','ummo-affair')
addt('tested-by-experiment','clever-hans sokal-affair')
addt('dragons-and-fossils','archaeoraptor tully-monster')
addt('cryptids','tully-monster')
addt('changed-understanding','tully-monster')
# batch 17 part 1
C.update({'rangi-papa':'myth-legend religion','kumulipo':'myth-legend religion','taniwha':'myth-legend','tupaia-chart':'history science-cosmos',
'taputapuatea':'archaeology religion history','moriori':'history lost-civilisations','taupo-hatepe':'catastrophes science-cosmos','kon-tiki':'history archaeology',
'bounty-pitcairn':'history','moa-extinction':'science-cosmos archaeology'})
addt('creation-myths','rangi-papa kumulipo')
addt('ocean-voyagers','tupaia-chart taputapuatea kon-tiki bounty-pitcairn')
addt('ancestral-homelands','taputapuatea')
addt('water-spirits','taniwha')
addt('serpent-beings','taniwha')
addt('erased-from-history','moriori')
addt('changed-understanding','tupaia-chart moriori kon-tiki')
addt('volcanoes-and-memory','taupo-hatepe')
addt('vanished-species','moa-extinction haasts-eagle')
addt('giant-birds','moa-extinction')
addt('pacific-wayfinding','tupaia-chart taputapuatea kon-tiki polynesia-america-contact hokulea-1976 lapita kupe hawaiki')
# batch 17 part 2
C.update({'timur-tomb-curse':'history anomalies','afrasiab-murals':'archaeology history','al-khwarizmi':'history science-cosmos','ai-khanoum':'archaeology history lost-civilisations',
'bamiyan-buddhas':'archaeology religion history','almas':'myth-legend anomalies','tengri':'religion myth-legend','manas-epic':'myth-legend history','aral-sea':'catastrophes history','tillya-tepe':'archaeology history'})
addt('curses-and-hauntings','timur-tomb-curse')
addt('hidden-tombs','timur-tomb-curse')
addt('silk-road','afrasiab-murals ai-khanoum tillya-tepe bamiyan-buddhas al-khwarizmi')
addt('knowledge-and-power','al-khwarizmi')
addt('rediscovered-civilisations','ai-khanoum')
addt('erased-from-history','bamiyan-buddhas')
addt('cryptids','almas')
addt('hidden-peoples','almas')
addt('sky-beings','tengri')
addt('sleeping-heroes','manas-epic')
addt('vanished-landscapes','aral-sea')
addt('lost-treasures','tillya-tepe')
addt('steppe-empires','tengri manas-epic timur-tomb-curse tillya-tepe issyk-golden-man scythian-amazons genghis-tomb deer-stones arkaim steppe-migration')
# batch 17 part 3
C.update({'columbus-eclipse-1504':'history science-cosmos','pelee-1902':'catastrophes history','bois-caiman':'history religion','soucouyant':'myth-legend',
'olduvai-gorge':'archaeology science-cosmos','little-foot':'archaeology science-cosmos','wonderwerk-fire':'archaeology science-cosmos','pinnacle-point':'archaeology science-cosmos',
'engaruka':'archaeology lost-civilisations history','kintu-buganda':'myth-legend history'})
addt('sky-omens','columbus-eclipse-1504')
addt('knowledge-and-power','columbus-eclipse-1504')
addt('volcanoes-and-memory','pelee-1902')
addt('suppressed-beliefs','bois-caiman')
addt('shapeshifters','soucouyant')
addt('mysterious-lights','soucouyant')
addt('human-origins','olduvai-gorge little-foot wonderwerk-fire pinnacle-point')
addt('water-engineering','engaruka')
addt('rediscovered-civilisations','engaruka')
addt('founding-ancestors','kintu-buganda')
addt('origin-of-death','kintu-buganda')
addt('mastering-fire','wonderwerk-fire pinnacle-point')
# batch 17 part 4
C.update({'lion-man':'archaeology myth-legend','hohle-fels-venus':'archaeology','schoningen-spears':'archaeology science-cosmos','kalambo-wood':'archaeology science-cosmos',
'harvey-circulation':'science-cosmos history','leeuwenhoek':'science-cosmos history','transit-of-venus-1769':'science-cosmos history','mary-toft':'hoaxes history',
'lying-stones':'hoaxes science-cosmos','vegetable-lamb':'myth-legend hoaxes'})
addt('shapeshifters','lion-man')
addt('human-origins','schoningen-spears kalambo-wood')
addt('ancient-technology','schoningen-spears kalambo-wood')
addt('changed-understanding','schoningen-spears kalambo-wood harvey-circulation leeuwenhoek')
addt('rejected-pioneers','harvey-circulation leeuwenhoek')
addt('ancient-astronomy','transit-of-venus-1769')
addt('ocean-voyagers','transit-of-venus-1769')
addt('hoaxes-exposed','mary-toft lying-stones vegetable-lamb')
addt('dragons-and-fossils','lying-stones')
addt('silk-road','vegetable-lamb')
addt('first-art','lion-man hohle-fels-venus blombos sulawesi-art chauvet lascaux altamira apollo-11-cave')
addt('scientific-revolution','harvey-circulation leeuwenhoek transit-of-venus-1769 heliocentrism lying-stones mary-toft tycho-supernova')
# batch 18 part 1 — Mainland SE Asia
C.update({
'bayon-faces':'archaeology religion history','ayutthaya-fall':'history catastrophes','dong-son-drums':'archaeology history',
'champa-kingdom':'history archaeology religion','hoa-binh-culture':'archaeology','phra-mae-thorani':'myth-legend religion',
'my-son-sanctuary':'archaeology religion history','pyu-ancient-cities':'archaeology history religion','sukhothai-kingdom':'history archaeology',
'trung-sisters':'history myth-legend'})
addt('southeast-asian-kingdoms','bayon-faces ayutthaya-fall dong-son-drums champa-kingdom my-son-sanctuary pyu-ancient-cities sukhothai-kingdom trung-sisters angkor bagan-pagan-kingdom oc-eo-funan srivijaya borobudur')
addt('serpent-beings','phra-mae-thorani dong-son-drums')
addt('sacred-kingship','bayon-faces champa-kingdom pyu-ancient-cities sukhothai-kingdom')
addt('civilisation-collapses','ayutthaya-fall')
addt('warrior-women','trung-sisters')
addt('human-origins','hoa-binh-culture')
addt('trade-networks','dong-son-drums champa-kingdom')
addt('silk-road','champa-kingdom')
# batch 18 part 2 — Andes / Amazon
C.update({
'capacocha':'archaeology religion history','chan-chan':'archaeology history lost-civilisations','quipu':'archaeology history anomalies',
'amazon-geoglyphs':'archaeology lost-civilisations','qhapaq-nan':'archaeology history','paracas-textiles':'archaeology',
'wari-empire':'archaeology history','machu-picchu':'archaeology history','coricancha':'archaeology religion history',
'huaca-del-sol':'archaeology religion history'})
addt('andean-empires','capacocha chan-chan quipu qhapaq-nan wari-empire machu-picchu coricancha huaca-del-sol puma-punku caral chavin sipan nazca-lines viracocha sacsayhuaman')
addt('human-sacrifice','capacocha huaca-del-sol')
addt('decipherments','quipu')
addt('ancient-technology','quipu qhapaq-nan')
addt('lost-civilisations','amazon-geoglyphs chan-chan wari-empire')
addt('rediscovered-civilisations','amazon-geoglyphs machu-picchu')
addt('changed-understanding','amazon-geoglyphs quipu')
addt('sun-cults','coricancha')
addt('giant-monuments','machu-picchu huaca-del-sol chan-chan')
addt('mummies','capacocha paracas-textiles')
# batch 18 part 3 — West Africa / Sahel / Nile
C.update({
'aksum-obelisks':'archaeology history','amanitore':'history archaeology','dogon-nommo':'myth-legend religion aliens-ufo',
'kanem-bornu':'history','kebra-nagast':'myth-legend religion history','sao-civilisation':'archaeology history lost-civilisations',
'djenne-djenno':'archaeology history','great-mosque-djenne':'history religion archaeology','askia-muhammad':'history religion',
'ashanti-golden-stool':'history religion myth-legend'})
addt('sahel-kingdoms','kanem-bornu askia-muhammad djenne-djenno great-mosque-djenne ashanti-golden-stool mansa-musa timbuktu-manuscripts sundiata wagadu-bida sao-civilisation')
addt('sacred-kingship','aksum-obelisks amanitore kebra-nagast ashanti-golden-stool')
addt('giant-monuments','aksum-obelisks great-mosque-djenne')
addt('warrior-women','amanitore')
addt('sky-beings','dogon-nommo')
addt('water-spirits','dogon-nommo')
addt('founding-ancestors','kebra-nagast dogon-nommo ashanti-golden-stool')
addt('lost-civilisations','sao-civilisation djenne-djenno')
addt('knowledge-and-power','askia-muhammad kebra-nagast')
addt('sacred-relics','ashanti-golden-stool kebra-nagast')
addt('rediscovered-civilisations','djenne-djenno')
# batch 18 part 4 — weird science / anomalies / UFOs / hoaxes
C.update({
'amityville':'hoaxes anomalies','area-51':'aliens-ufo history anomalies','cash-landrum':'aliens-ufo anomalies',
'operation-highjump':'history anomalies aliens-ufo','orontius-finaeus':'anomalies lost-civilisations history','archimedes':'science-cosmos history',
'ibn-al-haytham':'science-cosmos history','cairo-geniza':'history religion','grauballe-man':'archaeology religion',
'denisova-cave':'science-cosmos archaeology'})
addt('map-mysteries','orontius-finaeus piri-reis tupaia-chart')
addt('bog-bodies-and-offerings','grauballe-man tollund-man capacocha')
addt('denisovan-world','denisova-cave denisovan-tibet denisovans-papua neanderthal-dna homo-floresiensis')
addt('haunted-houses','amityville')
addt('polar-mysteries','operation-highjump lake-vostok')
addt('hoaxes-exposed','amityville')
addt('ufo-encounters','area-51 cash-landrum')
addt('cold-war-secrets','area-51 operation-highjump')
addt('seeing-what-we-expect','amityville cash-landrum orontius-finaeus')
addt('lost-civilisations','orontius-finaeus')
addt('ancient-technology','archimedes')
addt('knowledge-and-power','ibn-al-haytham cairo-geniza archimedes')
addt('changed-understanding','ibn-al-haytham denisova-cave archimedes')
addt('lost-libraries','cairo-geniza')
addt('human-origins','denisova-cave')
addt('human-sacrifice','grauballe-man')
addt('underground-worlds','area-51 operation-highjump')
addt('rejected-pioneers','ibn-al-haytham')
addt('scientific-revolution','ibn-al-haytham')
# batch 19 part 1 — Korea / Northeast Asia
C.update({
'anak-tomb':'archaeology history','seokguram':'archaeology religion history','hunminjeongeum':'history','dokkaebi':'myth-legend',
'korean-shamanism':'religion myth-legend history','silla-gold-crowns':'archaeology history','balhae':'history archaeology lost-civilisations',
'koryo-celadon':'history archaeology','jeju-samseong':'myth-legend history','hwandan-gogi':'hoaxes history lost-civilisations'})
addt('korean-kingdoms','anak-tomb seokguram hunminjeongeum silla-gold-crowns balhae koryo-celadon jeju-samseong hwandan-gogi')
addt('sacred-kingship','silla-gold-crowns seokguram hunminjeongeum')
addt('giant-monuments','seokguram')
addt('founding-ancestors','jeju-samseong')
addt('hoaxes-exposed','hwandan-gogi')
addt('lost-civilisations','balhae hwandan-gogi')
addt('shapeshifters','dokkaebi')
addt('suppressed-beliefs','korean-shamanism dokkaebi')
addt('silk-road','balhae koryo-celadon anak-tomb')
addt('decipherments','hunminjeongeum')
addt('hidden-tombs','anak-tomb silla-gold-crowns')
# batch 19 part 2 — Himalayas
C.update({
'potala-palace':'history religion archaeology','bon-religion':'religion myth-legend history','mustang-caves':'archaeology religion lost-civilisations',
'paro-taktsang':'religion history myth-legend','guge-kingdom':'history archaeology religion lost-civilisations','padmasambhava':'religion myth-legend',
'thang-tong-gyalpo':'history religion','druk-thunder-dragon':'myth-legend religion history','malla-kathmandu':'history archaeology religion',
'kumari-nepal':'religion history'})
addt('himalayan-kingdoms','potala-palace mustang-caves paro-taktsang guge-kingdom thang-tong-gyalpo druk-thunder-dragon malla-kathmandu kumari-nepal bon-religion padmasambhava')
addt('sacred-kingship','potala-palace kumari-nepal druk-thunder-dragon')
addt('serpent-beings','druk-thunder-dragon')
addt('sky-beings','padmasambhava druk-thunder-dragon')
addt('lost-civilisations','guge-kingdom mustang-caves')
addt('rediscovered-civilisations','guge-kingdom mustang-caves')
addt('underground-worlds','mustang-caves')
addt('sacred-relics','paro-taktsang potala-palace')
addt('civilising-teachers','padmasambhava thang-tong-gyalpo bon-religion')
addt('ancient-technology','thang-tong-gyalpo')
addt('suppressed-beliefs','bon-religion')
addt('giant-monuments','potala-palace paro-taktsang')
# batch 19 part 3 — Eastern Europe / Slavic / Balkans
C.update({
'rus-baptism':'history religion','firebird':'myth-legend','koschei':'myth-legend','vinca-symbols':'archaeology anomalies',
'battle-of-kosovo':'history myth-legend','bogomils':'religion history','painted-monasteries-bucovina':'religion history archaeology',
'thracian-kings':'archaeology history','cyril-methodius':'history religion','amber-room':'history anomalies catastrophes'})
addt('slavic-worlds','rus-baptism firebird koschei battle-of-kosovo bogomils painted-monasteries-bucovina cyril-methodius amber-room')
addt('balkan-crossroads','battle-of-kosovo bogomils painted-monasteries-bucovina thracian-kings vinca-symbols cyril-methodius')
addt('decipherments','vinca-symbols cyril-methodius')
addt('holy-wars','battle-of-kosovo bogomils rus-baptism')
addt('sleeping-heroes','battle-of-kosovo koschei')
addt('shapeshifters','firebird koschei')
addt('lost-treasures','amber-room thracian-kings')
addt('hidden-tombs','thracian-kings')
addt('suppressed-beliefs','bogomils')
addt('first-art','vinca-symbols painted-monasteries-bucovina')
addt('knowledge-and-power','cyril-methodius rus-baptism')
addt('erased-from-history','amber-room')
addt('changed-understanding','vinca-symbols')
# batch 19 part 4 — weird science / anomalies / UFOs / hoaxes
C.update({
'falcon-lake-1967':'aliens-ufo anomalies','solway-spaceman':'aliens-ufo anomalies hoaxes','jwst-early-galaxies':'science-cosmos anomalies',
'schweitzer-dino-soft-tissue':'science-cosmos anomalies','kelly-hopkinsville':'aliens-ufo anomalies','karahan-tepe':'archaeology anomalies lost-civilisations',
'wolfsegg-iron':'anomalies hoaxes archaeology','burrows-cave':'hoaxes archaeology',
'london-hammer':'anomalies hoaxes'})
addt('ufo-encounters','falcon-lake-1967 kelly-hopkinsville kecksburg-1965 solway-spaceman')
addt('seeing-what-we-expect','solway-spaceman kelly-hopkinsville falcon-lake-1967')
addt('hoaxes-exposed','burrows-cave wolfsegg-iron london-hammer')
addt('out-of-place-artifacts','wolfsegg-iron london-hammer burrows-cave')
addt('lost-civilisations','karahan-tepe')
addt('hunter-gatherer-monuments','karahan-tepe')
addt('changed-understanding','jwst-early-galaxies schweitzer-dino-soft-tissue karahan-tepe')
addt('dragons-and-fossils','schweitzer-dino-soft-tissue')
addt('tested-by-experiment','schweitzer-dino-soft-tissue jwst-early-galaxies')
addt('cold-war-secrets','kecksburg-1965 falcon-lake-1967')
addt('anomalous-photos','solway-spaceman')
addt('gobekli-cluster','karahan-tepe gobekli-tepe')
# batch 20 part 1 — Celtic / Insular Atlantic
C.update({
'book-of-kells':'history religion archaeology','hill-of-tara':'archaeology history myth-legend','cu-chulainn':'myth-legend','mabinogion':'myth-legend',
'fionn-mac-cumhaill':'myth-legend','cattle-raid-cooley':'myth-legend','lindisfarne-gospels':'history religion archaeology','iona-abbey':'history religion archaeology',
'pictish-symbol-stones':'archaeology anomalies history','manannan-mac-lir':'myth-legend religion'})
addt('celtic-worlds','book-of-kells hill-of-tara cu-chulainn mabinogion fionn-mac-cumhaill cattle-raid-cooley lindisfarne-gospels iona-abbey pictish-symbol-stones manannan-mac-lir')
addt('sacred-kingship','hill-of-tara cu-chulainn fionn-mac-cumhaill')
addt('lost-libraries','book-of-kells lindisfarne-gospels')
addt('decipherments','pictish-symbol-stones')
addt('water-spirits','manannan-mac-lir')
addt('civilising-teachers','iona-abbey lindisfarne-gospels')
addt('first-art','book-of-kells lindisfarne-gospels pictish-symbol-stones')
addt('sleeping-heroes','cu-chulainn fionn-mac-cumhaill')
addt('shapeshifters','mabinogion manannan-mac-lir cu-chulainn')
addt('giant-monuments','hill-of-tara iona-abbey')
# batch 20 part 2 — Iran / Caucasus / Persia
C.update({
'persepolis':'archaeology history','sasanian-empire':'history archaeology religion','parthian-empire':'history archaeology','armenian-alphabet':'history religion',
'etchmiadzin':'religion history archaeology','shahnameh':'myth-legend history','mithraism':'religion history archaeology','manichaeism':'religion history',
'taq-kasra':'archaeology history','pasargadae':'archaeology history'})
addt('iranian-worlds','persepolis sasanian-empire parthian-empire shahnameh mithraism manichaeism taq-kasra pasargadae')
addt('caucasus-crossroads','armenian-alphabet etchmiadzin')
addt('decipherments','armenian-alphabet')
addt('sacred-kingship','persepolis sasanian-empire pasargadae etchmiadzin')
addt('giant-monuments','persepolis taq-kasra pasargadae etchmiadzin')
addt('silk-road','parthian-empire sasanian-empire manichaeism')
addt('holy-wars','sasanian-empire manichaeism')
addt('suppressed-beliefs','mithraism manichaeism')
addt('civilising-teachers','armenian-alphabet manichaeism')
addt('secret-societies','mithraism')
addt('lost-civilisations','parthian-empire')
addt('rediscovered-civilisations','persepolis pasargadae taq-kasra')
# batch 20 part 3 — Africa / Americas / Finnish
C.update({
'yoruba-orisha':'myth-legend religion','oduduwa':'myth-legend history','ifa-divination':'religion history','mapuche-resistance':'history',
'guarani-land-without-evil':'myth-legend religion','tiwanaku':'archaeology lost-civilisations history','kalevala-epic':'myth-legend history','vainamoinen':'myth-legend',
'kingdom-of-kongo':'history religion','swahili-coast':'history archaeology religion'})
addt('yoruba-worlds','yoruba-orisha oduduwa ifa-divination')
addt('southern-cone','mapuche-resistance guarani-land-without-evil')
addt('founding-ancestors','oduduwa vainamoinen')
addt('sacred-kingship','oduduwa kingdom-of-kongo')
addt('civilising-teachers','oduduwa vainamoinen ifa-divination')
addt('lost-civilisations','tiwanaku')
addt('rediscovered-civilisations','tiwanaku')
addt('giant-monuments','tiwanaku')
addt('silk-road','swahili-coast')
addt('holy-wars','mapuche-resistance kingdom-of-kongo')
addt('sky-beings','yoruba-orisha oduduwa')
addt('water-spirits','yoruba-orisha guarani-land-without-evil')
addt('lost-treasures','tiwanaku kalevala-epic')
addt('knowledge-and-power','ifa-divination kalevala-epic kingdom-of-kongo')
addt('andean-empires','tiwanaku')
addt('sahel-kingdoms','kingdom-of-kongo')
# batch 20 part 4 — anomalies / chronology wars / UFOs / Neolithic
C.update({
'phantom-time-hypothesis':'hoaxes history anomalies','fomenko-new-chronology':'hoaxes history anomalies','tartarian-architecture':'hoaxes anomalies lost-civilisations','freemasonry-origins':'history religion anomalies',
'valensole-1965':'aliens-ufo anomalies','trans-en-provence-1981':'aliens-ufo anomalies','hudson-valley-ufo':'aliens-ufo anomalies',
'sayburc':'archaeology anomalies lost-civilisations','ain-ghazal':'archaeology history religion'})
addt('chronology-wars','phantom-time-hypothesis fomenko-new-chronology tartarian-architecture')
addt('hoaxes-exposed','phantom-time-hypothesis fomenko-new-chronology tartarian-architecture')
addt('secret-societies','freemasonry-origins')
addt('ufo-encounters','valensole-1965 trans-en-provence-1981 hudson-valley-ufo belgian-ufo-wave')
addt('seeing-what-we-expect','hudson-valley-ufo belgian-ufo-wave valensole-1965')
addt('gobekli-cluster','sayburc ain-ghazal')
addt('hunter-gatherer-monuments','sayburc ain-ghazal')
addt('lost-civilisations','tartarian-architecture sayburc')
addt('changed-understanding','sayburc ain-ghazal phantom-time-hypothesis')
addt('tested-by-experiment','trans-en-provence-1981')
addt('cold-war-secrets','belgian-ufo-wave hudson-valley-ufo')
addt('erased-from-history','tartarian-architecture phantom-time-hypothesis fomenko-new-chronology')
addt('first-art','ain-ghazal sayburc')
addt('out-of-place-artifacts','tartarian-architecture')
# batch 21 part 1 — Horn of Africa / Nubia / Madagascar / Byzantium
C.update({
'yeha-temple':'archaeology history','fasil-ghebbi':'history archaeology','tiya-stelae':'archaeology anomalies','makuria-faras':'history religion archaeology',
'queen-gudit':'history myth-legend','famadihana':'religion history','ambohimanga':'history religion','hagia-sophia':'history religion archaeology',
'fall-of-constantinople':'history myth-legend','nika-riots':'history catastrophes'})
addt('horn-of-africa','yeha-temple fasil-ghebbi tiya-stelae makuria-faras queen-gudit aksum aksum-obelisks lalibela kebra-nagast queen-of-sheba punt laas-geel kerma meroe prester-john')
addt('byzantine-world','hagia-sophia fall-of-constantinople nika-riots greek-fire justinian-plague marble-emperor seven-sleepers rus-baptism cyril-methodius volcanic-winter-536 donation-of-constantine')
addt('rediscovered-civilisations','yeha-temple makuria-faras')
addt('erased-from-history','makuria-faras')
addt('outsider-builder-claims','yeha-temple fasil-ghebbi tiya-stelae')
addt('giant-monuments','tiya-stelae hagia-sophia')
addt('warrior-women','queen-gudit')
addt('civilisation-collapses','queen-gudit fall-of-constantinople')
addt('sacred-kingship','ambohimanga fasil-ghebbi')
addt('sleeping-heroes','fall-of-constantinople')
addt('holy-wars','fall-of-constantinople')
addt('collective-experiences','nika-riots')
addt('madagascar-worlds','famadihana ambohimanga madagascar-settlement roc-elephant-bird vazimba-kalanoro')
addt('deep-oral-memory','queen-gudit')
# batch 21 part 2 — Mongolia / Siberia / Arctic / Mesopotamia / Anatolia
C.update({
'karakorum':'history archaeology','secret-history-mongols':'history myth-legend','malta-boy':'science-cosmos archaeology','orkhon-inscriptions':'history archaeology',
'patomskiy-crater':'anomalies science-cosmos','andree-balloon':'history','zhokhov-island':'archaeology science-cosmos','royal-cemetery-ur':'archaeology history religion',
'code-of-hammurabi':'history archaeology','kanesh-archives':'history archaeology'})
addt('mongolia-and-siberia','karakorum secret-history-mongols malta-boy orkhon-inscriptions patomskiy-crater zhokhov-island genghis-tomb deer-stones tengri almas death-worm siberian-ice-maiden denisova-cave tunguska shigir-idol kamikaze-typhoons')
addt('mesopotamia-and-anatolia','royal-cemetery-ur code-of-hammurabi kanesh-archives gilgamesh sumerian-king-list sargon-akkad ashurbanipal-library enuma-elish descent-of-inanna apkallu-oannes anunnaki etemenanki hanging-gardens ebla-tablets hattusa-hittites catalhoyuk writing')
addt('steppe-empires','karakorum secret-history-mongols orkhon-inscriptions')
addt('silk-road','karakorum')
addt('automata-and-robots','karakorum')
addt('sky-beings','secret-history-mongols')
addt('founding-ancestors','secret-history-mongols')
addt('genetic-migrations','malta-boy zhokhov-island')
addt('first-americans','malta-boy')
addt('human-origins','malta-boy')
addt('changed-understanding','malta-boy')
addt('decipherments','orkhon-inscriptions')
addt('origins-of-writing','orkhon-inscriptions kanesh-archives')
addt('cosmic-impacts','patomskiy-crater')
addt('polar-mysteries','andree-balloon zhokhov-island')
addt('disappearances','andree-balloon')
addt('lost-evidence','andree-balloon')
addt('vanished-landscapes','zhokhov-island')
addt('human-sacrifice','royal-cemetery-ur')
addt('flood-myths','royal-cemetery-ur')
addt('hidden-tombs','royal-cemetery-ur')
addt('sacred-kingship','code-of-hammurabi royal-cemetery-ur')
addt('trade-networks','kanesh-archives')
addt('knowledge-and-power','code-of-hammurabi')
# batch 21 part 3 — Native North America / Anatolia / deep-time Earth / Indonesia-Philippines
C.update({
'poverty-point':'archaeology history','walam-olum':'hoaxes myth-legend','sky-woman':'myth-legend religion','newark-earthworks':'archaeology history science-cosmos',
'nemrut-dag':'archaeology history religion','messinian-zanclean':'science-cosmos catastrophes','jack-hills-zircons':'science-cosmos','petm':'science-cosmos catastrophes',
'prambanan':'archaeology religion myth-legend','battle-of-mactan':'history myth-legend'})
addt('native-north-america','poverty-point walam-olum sky-woman newark-earthworks cahokia serpent-mound spiro-mounds mound-builders-myth haudenosaunee-eclipse chaco-canyon mesa-verde ghost-dance bighorn-medicine-wheel piasa thunderbird wendigo kushtaka skinwalker raven-tradition ozette-village kennewick-man mazama-klamath')
addt('deep-time-earth','messinian-zanclean jack-hills-zircons petm earth-forms great-oxidation snowball-earth ediacaran-biota cambrian great-dying late-heavy-bombardment giant-impact-moon kpg vredefort plate-tectonics')
addt('hunter-gatherer-monuments','poverty-point')
addt('giant-monuments','poverty-point newark-earthworks nemrut-dag prambanan')
addt('trade-networks','poverty-point')
addt('hoaxes-exposed','walam-olum')
addt('forged-documents','walam-olum')
addt('ancestral-homelands','walam-olum')
addt('outsider-builder-claims','walam-olum newark-earthworks')
addt('creation-myths','sky-woman')
addt('sky-beings','sky-woman')
addt('ancient-astronomy','newark-earthworks nemrut-dag')
addt('hidden-tombs','nemrut-dag')
addt('sacred-kingship','nemrut-dag')
addt('vanished-landscapes','messinian-zanclean')
addt('flood-myths','messinian-zanclean')
addt('mass-extinctions','petm')
addt('changed-understanding','jack-hills-zircons messinian-zanclean')
addt('southeast-asian-kingdoms','prambanan')
addt('petrified-beings','prambanan battle-of-mactan')
addt('sleeping-heroes','battle-of-mactan')
addt('ocean-voyagers','battle-of-mactan')
# batch 21 part 4 — anomalies / UFOs / cryptids / hoaxes / recent science
C.update({
'ebu-gogo':'myth-legend anomalies','pink-face-atapuerca':'science-cosmos archaeology','mantell-1948':'aliens-ufo history','pascagoula-1973':'aliens-ufo anomalies',
'travis-walton-1975':'aliens-ufo anomalies','ohare-2006':'aliens-ufo anomalies','ogopogo':'myth-legend anomalies','dover-demon':'anomalies myth-legend',
'calaveras-skull':'hoaxes archaeology','kinderhook-plates':'hoaxes religion'})
addt('close-encounters','pascagoula-1973 travis-walton-1975 betty-barney-hill kelly-hopkinsville flatwoods-monster socorro-zamora valensole-1965 falcon-lake-1967 dover-demon')
addt('ufo-encounters','mantell-1948 pascagoula-1973 travis-walton-1975 ohare-2006')
addt('official-ufo-investigations','mantell-1948')
addt('seeing-what-we-expect','mantell-1948 ohare-2006 dover-demon')
addt('cryptids','ebu-gogo ogopogo dover-demon')
addt('giants-and-little-people','ebu-gogo')
addt('deep-oral-memory','ebu-gogo sky-woman')
addt('human-origins','ebu-gogo pink-face-atapuerca')
addt('changed-understanding','pink-face-atapuerca calaveras-skull')
addt('water-spirits','ogopogo')
addt('serpent-beings','ogopogo')
addt('hoaxes-exposed','calaveras-skull kinderhook-plates')
addt('forged-documents','kinderhook-plates')
addt('first-americans','calaveras-skull')
addt('out-of-place-artifacts','calaveras-skull kinderhook-plates')
# batch 22 part 1 — dynastic Egypt & the Levant
C.update({
'narmer-palette':'archaeology history','diary-of-merer':'archaeology history','amarna-letters':'history archaeology','battle-of-kadesh':'history archaeology',
'osiris-myth':'myth-legend religion','abu-simbel':'archaeology history science-cosmos','tel-dan-stele':'archaeology history religion','mesha-stele':'archaeology history religion',
'natufian-culture':'archaeology history','proto-sinaitic-script':'archaeology history'})
addt('egypt-of-the-pharaohs','narmer-palette diary-of-merer amarna-letters battle-of-kadesh osiris-myth abu-simbel proto-sinaitic-script great-pyramid sphinx-water hatshepsut akhenaten tutankhamun-tomb pharaohs-curse dendera-light saqqara-bird helicopter-hieroglyphs punt cambyses-army nabta-playa thonis-heracleion necho-circumnavigation')
addt('levant-crossroads','amarna-letters tel-dan-stele mesha-stele natufian-culture proto-sinaitic-script battle-of-kadesh jericho-tower ugarit-baal dead-sea-scrolls copper-scroll baalbek ain-ghazal exodus ark-covenant')
addt('royal-propaganda','narmer-palette battle-of-kadesh mesha-stele tel-dan-stele cyrus-cylinder behistun ashoka-edicts')
addt('sacred-kingship','narmer-palette osiris-myth abu-simbel')
addt('giant-monuments','abu-simbel')
addt('ancient-astronomy','abu-simbel osiris-myth')
addt('outsider-builder-claims','diary-of-merer')
addt('origins-of-writing','proto-sinaitic-script amarna-letters')
addt('decipherments','proto-sinaitic-script mesha-stele')
addt('bronze-age-world','amarna-letters battle-of-kadesh')
addt('changed-understanding','diary-of-merer natufian-culture')
addt('creation-myths','osiris-myth')
addt('origin-of-death','osiris-myth')
addt('divine-punishment','mesha-stele')
addt('hunter-gatherer-monuments','natufian-culture')
addt('cosmic-impacts','natufian-culture')
addt('lost-evidence','mesha-stele')
# batch 22 part 2 — Ottoman/Safavid, Caribbean, Central America
C.update({
'battle-of-vienna-1683':'history myth-legend','devshirme-janissaries':'history religion','naqsh-e-jahan':'history archaeology religion','shah-ismail':'history religion',
'haitian-revolution':'history religion','kalinago-caribs':'history archaeology','joya-de-ceren':'archaeology catastrophes','copan-stairway':'archaeology history',
'ciudad-blanca':'lost-civilisations archaeology myth-legend','cadejo':'myth-legend anomalies'})
addt('ottoman-and-safavid','battle-of-vienna-1683 devshirme-janissaries naqsh-e-jahan shah-ismail hezarfen-flight sabbatai-zevi fall-of-constantinople piri-reis')
addt('caribbean-worlds','haitian-revolution kalinago-caribs bois-caiman taino-ocean-gourd taino-survival port-royal soucouyant haitian-zombies columbus-eclipse-1504 jal-1628')
addt('central-america','joya-de-ceren copan-stairway ciudad-blanca cadejo diquis-spheres bonampak-murals san-bartolo-murals aguada-fenix pakal-lid maya-collapse maya-script mesoamerican-ballgame chichen-equinox')
addt('stories-proven-true','ciudad-blanca')
addt('myths-about-history','battle-of-vienna-1683 kalinago-caribs haitian-revolution')
addt('holy-wars','battle-of-vienna-1683')
addt('millenarian-movements','shah-ismail')
addt('returning-saviours','shah-ismail')
addt('sacred-kingship','shah-ismail copan-stairway')
addt('erased-from-history','haitian-revolution kalinago-caribs')
addt('suppressed-beliefs','haitian-revolution')
addt('volcanoes-and-memory','joya-de-ceren')
addt('rediscovered-civilisations','ciudad-blanca joya-de-ceren')
addt('lost-civilisations','ciudad-blanca')
addt('civilisation-collapses','copan-stairway')
addt('origins-of-writing','copan-stairway')
addt('decipherments','copan-stairway')
addt('raised-in-isolation','devshirme-janissaries')
addt('secret-societies','devshirme-janissaries')
addt('shapeshifters','cadejo')
addt('cryptids','cadejo')
addt('giant-monuments','naqsh-e-jahan')
addt('strange-sounds','naqsh-e-jahan')
# batch 22 part 3 — Arctic, Pacific Northwest, Philippines/Indonesia, Oceania
C.update({
'inuksuk':'history archaeology','sieidi':'religion myth-legend archaeology','potlatch-ban':'history religion','sgang-gwaay':'history archaeology',
'tabon-caves':'archaeology science-cosmos','code-of-kalantiaw':'hoaxes history','java-man':'science-cosmos archaeology','degei':'myth-legend religion',
'marshall-stick-charts':'history science-cosmos','toraja-funerals':'history religion'})
addt('arctic-peoples','inuksuk sieidi sedna qalupalik tuniit sami-drums franklin-expedition kap-kobenhavn-edna')
addt('pacific-northwest','potlatch-ban sgang-gwaay raven-tradition kushtaka ozette-village cascadia-1700 kennewick-man thunderbird')
addt('island-southeast-asia','tabon-caves code-of-kalantiaw java-man toraja-funerals battle-of-mactan homo-luzonensis laguna-copperplate manananggal bakunawa ifugao-terraces homo-floresiensis ebu-gogo prambanan borobudur majapahit srivijaya nyai-roro-kidul orang-pendek sulawesi-art')
addt('pacific-wayfinding','marshall-stick-charts')
addt('ocean-voyagers','marshall-stick-charts tabon-caves')
addt('native-north-america','potlatch-ban sgang-gwaay inuksuk')
addt('suppressed-beliefs','potlatch-ban sieidi')
addt('erased-from-history','potlatch-ban')
addt('plagues-and-epidemics','sgang-gwaay')
addt('sacred-relics','potlatch-ban')
addt('hoaxes-exposed','code-of-kalantiaw')
addt('forged-documents','code-of-kalantiaw')
addt('human-origins','java-man tabon-caves')
addt('first-art','java-man')
addt('changed-understanding','java-man code-of-kalantiaw')
addt('creation-myths','degei')
addt('born-from-eggs','degei')
addt('serpent-beings','degei')
addt('earthquake-lore','degei')
addt('founding-ancestors','degei')
addt('mummies','toraja-funerals')
addt('madagascar-worlds','toraja-funerals')
addt('otherworld-visits','tabon-caves toraja-funerals')
# batch 22 part 4 — modern mysteries, science, cryptids, hoaxes
C.update({
'flannan-isles-1900':'anomalies history','mad-gasser-mattoon':'anomalies history','ghost-rockets-1946':'aliens-ufo anomalies history','higgs-boson-2012':'science-cosmos history',
'h-pylori-ulcers':'science-cosmos history','champ-lake-champlain':'myth-legend anomalies','vinland-map':'hoaxes history','glozel':'hoaxes archaeology anomalies',
'chernobyl-1986':'history catastrophes science-cosmos','spanish-flu-1918':'history catastrophes science-cosmos'})
addt('nuclear-age','chernobyl-1986 trinity-1945 tsar-bomba starfish-prime vela-incident oklo')
addt('disappearances','flannan-isles-1900')
addt('sea-mysteries','flannan-isles-1900')
addt('modern-legends','flannan-isles-1900 mad-gasser-mattoon')
addt('collective-experiences','mad-gasser-mattoon ghost-rockets-1946 tanganyika-laughter dancing-plague')
addt('monster-panics','mad-gasser-mattoon')
addt('seeing-what-we-expect','mad-gasser-mattoon ghost-rockets-1946 champ-lake-champlain')
addt('ufo-encounters','ghost-rockets-1946')
addt('cold-war-secrets','ghost-rockets-1946 chernobyl-1986')
addt('mysterious-lights','ghost-rockets-1946')
addt('changed-understanding','higgs-boson-2012 h-pylori-ulcers vinland-map')
addt('tested-by-experiment','higgs-boson-2012 h-pylori-ulcers')
addt('rejected-pioneers','h-pylori-ulcers')
addt('accidental-discoveries','h-pylori-ulcers')
addt('cryptids','champ-lake-champlain')
addt('water-spirits','champ-lake-champlain')
addt('anomalous-photos','champ-lake-champlain')
addt('myths-about-history','champ-lake-champlain')
addt('hoaxes-exposed','vinland-map glozel')
addt('forged-documents','vinland-map')
addt('map-mysteries','vinland-map')
addt('out-of-place-artifacts','glozel')
addt('origins-of-writing','glozel')
addt('sky-omens','chernobyl-1986')
addt('plagues-and-epidemics','spanish-flu-1918')
# batch 23 part 1 — Classical Greece & Rome
C.update({
'alexander-the-great':'history myth-legend archaeology','eratosthenes-earth':'science-cosmos history','thermopylae':'history','mask-of-agamemnon':'archaeology history hoaxes',
'sibylline-books':'history religion myth-legend','caesars-comet':'history science-cosmos religion','teutoburg-forest':'history archaeology','ninth-legion':'history archaeology anomalies',
'liqian-roman-legion':'history anomalies','hypatia':'history science-cosmos religion'})
addt('classical-world','alexander-the-great eratosthenes-earth thermopylae mask-of-agamemnon sibylline-books caesars-comet teutoburg-forest ninth-legion liqian-roman-legion hypatia delphi-oracle antikythera archimedes troy library-alexandria rome-founding rome-fall pompeii eleusinian-mysteries talos-automaton deucalion golden-fleece nemi-ships herculaneum-papyri ai-khanoum')
addt('lost-legions','ninth-legion liqian-roman-legion teutoburg-forest cambyses-army')
addt('resistance-to-empire','thermopylae teutoburg-forest mapuche-resistance haitian-revolution trung-sisters nzinga bois-caiman ghost-dance')
addt('hidden-tombs','alexander-the-great')
addt('returning-saviours','alexander-the-great')
addt('sacred-kingship','alexander-the-great caesars-comet')
addt('royal-propaganda','caesars-comet')
addt('sky-omens','caesars-comet')
addt('myths-about-history','eratosthenes-earth thermopylae mask-of-agamemnon ninth-legion hypatia')
addt('ancient-astronomy','eratosthenes-earth caesars-comet hypatia')
addt('changed-understanding','eratosthenes-earth mask-of-agamemnon ninth-legion')
addt('forged-documents','mask-of-agamemnon')
addt('bronze-age-world','mask-of-agamemnon')
addt('hidden-scriptures','sibylline-books')
addt('lost-libraries','sibylline-books hypatia')
addt('knowledge-and-power','sibylline-books hypatia')
addt('disappearances','ninth-legion')
addt('silk-road','liqian-roman-legion')
addt('genetic-migrations','liqian-roman-legion')
addt('visionary-women','hypatia')
addt('suppressed-beliefs','hypatia')
addt('iranian-worlds','alexander-the-great')
# batch 23 part 2 — medieval Europe & the Islamic world
C.update({
'codex-gigas':'history religion myth-legend','rok-runestone':'history archaeology myth-legend catastrophes','lambton-worm':'myth-legend','golem-of-prague':'myth-legend religion',
'malleus-maleficarum':'history religion','bayeux-comet-1066':'history science-cosmos','ibn-battuta':'history','hildegard-of-bingen':'religion history science-cosmos',
'melusine':'myth-legend','mandeville-travels':'history myth-legend hoaxes'})
addt('witch-hunts','malleus-maleficarum salem')
addt('ciphers-and-codes','rok-runestone voynich tamam-shud john-dee-enochian rongorongo phaistos-disc linear-a harappan-script')
addt('travellers-tales','ibn-battuta mandeville-travels xuanzang-journey ibn-fadlan brendan-voyage necho-circumnavigation zheng-he')
addt('curses-and-hauntings','codex-gigas lambton-worm')
addt('lost-libraries','codex-gigas')
addt('world-ages-and-resets','rok-runestone')
addt('volcanoes-and-memory','rok-runestone volcanic-winter-536')
addt('dragons-and-fossils','lambton-worm')
addt('serpent-beings','lambton-worm melusine')
addt('water-spirits','lambton-worm melusine')
addt('automata-and-robots','golem-of-prague talos-automaton')
addt('suppressed-beliefs','malleus-maleficarum')
addt('collective-experiences','malleus-maleficarum')
addt('myths-about-history','malleus-maleficarum mandeville-travels')
addt('sky-omens','bayeux-comet-1066')
addt('royal-propaganda','bayeux-comet-1066 melusine')
addt('sahel-kingdoms','ibn-battuta')
addt('visionary-women','hildegard-of-bingen')
addt('altered-states','hildegard-of-bingen')
addt('shapeshifters','melusine')
addt('founding-ancestors','melusine')
addt('giants-and-little-people','mandeville-travels')
addt('hidden-kingdoms','mandeville-travels')
# batch 23 part 3 — Africa, Asia & the Americas
C.update({
'hanno-periplus':'history anomalies','mutapa-ophir':'history archaeology lost-civilisations','battle-of-adwa':'history religion','heike-crabs':'myth-legend science-cosmos anomalies',
'ainu':'history archaeology','peach-blossom-spring':'myth-legend','hampi-vijayanagara':'history archaeology myth-legend religion','monte-alban':'archaeology history',
'pueblo-revolt':'history religion','fountain-of-youth':'myth-legend history'})
addt('earthly-paradises','peach-blossom-spring fountain-of-youth shambhala hy-brasil guarani-land-without-evil prester-john el-dorado paititi kitezh')
addt('resistance-to-empire','battle-of-adwa pueblo-revolt ainu')
addt('travellers-tales','hanno-periplus')
addt('ocean-voyagers','hanno-periplus')
addt('outsider-builder-claims','mutapa-ophir')
addt('lost-treasures','mutapa-ophir')
addt('trade-networks','mutapa-ophir')
addt('rediscovered-civilisations','mutapa-ophir hampi-vijayanagara')
addt('horn-of-africa','battle-of-adwa')
addt('sacred-relics','battle-of-adwa')
addt('pareidolia','heike-crabs')
addt('seeing-what-we-expect','heike-crabs')
addt('curses-and-hauntings','heike-crabs')
addt('genetic-migrations','ainu')
addt('erased-from-history','ainu')
addt('hidden-kingdoms','peach-blossom-spring')
addt('time-slips','peach-blossom-spring')
addt('civilisation-collapses','hampi-vijayanagara')
addt('central-america','monte-alban')
addt('human-sacrifice','monte-alban')
addt('origins-of-writing','monte-alban')
addt('ancient-astronomy','monte-alban')
addt('native-north-america','pueblo-revolt')
addt('millenarian-movements','pueblo-revolt')
addt('elixirs-of-immortality','fountain-of-youth')
addt('myths-about-history','fountain-of-youth')
addt('caribbean-worlds','fountain-of-youth')
# batch 23 part 4 — modern mysteries, fringe theories, hoaxes, origin of life
C.update({
'oak-island':'history anomalies hoaxes','beale-ciphers':'history hoaxes anomalies','symmes-hollow-earth':'history science-cosmos lost-civilisations','shaver-mystery':'hoaxes anomalies lost-civilisations aliens-ufo',
'ley-lines':'anomalies archaeology lost-civilisations','velikovsky-worlds-in-collision':'science-cosmos catastrophes religion','versailles-time-slip-1901':'anomalies history','princess-caraboo':'hoaxes history',
'origin-of-species-1859':'science-cosmos history religion','miller-urey-1953':'science-cosmos'})
addt('fringe-theories','symmes-hollow-earth shaver-mystery ley-lines velikovsky-worlds-in-collision n-rays martian-canals mesmer lemuria-mu chariots-of-the-gods phantom-time-hypothesis fomenko-new-chronology')
addt('how-life-began','miller-urey-1953 origin-of-species-1859 alh84001 great-oxidation ediacaran-biota cambrian venus-phosphine')
addt('ciphers-and-codes','beale-ciphers')
addt('lost-treasures','oak-island beale-ciphers')
addt('curses-and-hauntings','oak-island versailles-time-slip-1901')
addt('secret-societies','oak-island beale-ciphers')
addt('modern-legends','oak-island beale-ciphers shaver-mystery')
addt('underground-worlds','symmes-hollow-earth shaver-mystery')
addt('polar-mysteries','symmes-hollow-earth')
addt('lost-continents','shaver-mystery')
addt('ufo-encounters','shaver-mystery')
addt('stone-circles','ley-lines')
addt('ancient-astronomy','ley-lines')
addt('cosmic-impacts','velikovsky-worlds-in-collision')
addt('chronology-wars','velikovsky-worlds-in-collision')
addt('world-ages-and-resets','velikovsky-worlds-in-collision')
addt('rejected-pioneers','velikovsky-worlds-in-collision')
addt('time-slips','versailles-time-slip-1901')
addt('collective-experiences','versailles-time-slip-1901 shaver-mystery')
addt('seeing-what-we-expect','versailles-time-slip-1901 princess-caraboo')
addt('impostors-and-lost-heirs','princess-caraboo')
addt('hoaxes-exposed','princess-caraboo beale-ciphers')
addt('changed-understanding','origin-of-species-1859 miller-urey-1953 symmes-hollow-earth')
addt('human-origins','origin-of-species-1859')
addt('tested-by-experiment','miller-urey-1953')
addt('life-beyond-earth','miller-urey-1953')
# batch 24 part 1 — ancient Near East & Mediterranean
C.update({
'atrahasis':'myth-legend religion catastrophes','ishtar-gate':'history archaeology myth-legend','rosetta-stone':'history archaeology','galilee-boat':'archaeology history religion',
'colossus-of-rhodes':'history archaeology','lighthouse-of-alexandria':'history archaeology lost-civilisations','minoan-snake-goddess':'archaeology religion hoaxes','nimrud-lens':'archaeology anomalies',
'cyclops-dwarf-elephants':'myth-legend science-cosmos archaeology','tall-el-hammam':'archaeology catastrophes religion'})
addt('flood-myths','atrahasis')
addt('creation-myths','atrahasis')
addt('divine-punishment','atrahasis tall-el-hammam')
addt('mesopotamia-and-anatolia','atrahasis ishtar-gate nimrud-lens')
addt('anunnaki-claims','atrahasis anunnaki')
addt('serpent-beings','ishtar-gate')
addt('cryptids','ishtar-gate')
addt('dragons-and-fossils','ishtar-gate cyclops-dwarf-elephants')
addt('decipherments','rosetta-stone')
addt('egypt-of-the-pharaohs','rosetta-stone lighthouse-of-alexandria')
addt('changed-understanding','rosetta-stone cyclops-dwarf-elephants')
addt('levant-crossroads','galilee-boat tall-el-hammam')
addt('rain-and-drought','galilee-boat')
addt('sacred-relics','galilee-boat')
addt('wonders-of-the-world','colossus-of-rhodes lighthouse-of-alexandria great-pyramid hanging-gardens')
addt('classical-world','colossus-of-rhodes lighthouse-of-alexandria cyclops-dwarf-elephants')
addt('earthquake-lore','colossus-of-rhodes lighthouse-of-alexandria')
addt('giant-monuments','colossus-of-rhodes lighthouse-of-alexandria')
addt('myths-about-history','colossus-of-rhodes')
addt('bronze-age-world','minoan-snake-goddess tall-el-hammam')
addt('forged-documents','minoan-snake-goddess')
addt('hoaxes-exposed','minoan-snake-goddess')
addt('seeing-what-we-expect','minoan-snake-goddess nimrud-lens')
addt('ancient-technology','nimrud-lens')
addt('out-of-place-artifacts','nimrud-lens')
addt('ancient-astronomy','nimrud-lens')
addt('giants-and-little-people','cyclops-dwarf-elephants')
addt('cosmic-impacts','tall-el-hammam')
# batch 24 part 2 — South & East Asia
C.update({
'ramayana':'myth-legend religion','change-moon-goddess':'myth-legend science-cosmos','penglai':'myth-legend','shennong':'myth-legend history',
'yamato-takeru':'myth-legend history','ajanta-caves':'archaeology religion history','todaiji-great-buddha':'history religion','priest-king-mohenjo-daro':'archaeology history',
'ta-prohm-stegosaurus':'archaeology anomalies','chola-srivijaya-1025':'history'})
addt('south-asian-epics','ramayana mahabharata-kurukshetra manu samudra-manthan')
addt('ancient-flight','ramayana')
addt('sacred-kingship','ramayana yamato-takeru todaiji-great-buddha priest-king-mohenjo-daro')
addt('elixirs-of-immortality','change-moon-goddess penglai')
addt('moon-myths','change-moon-goddess hou-yi')
addt('space-race','change-moon-goddess')
addt('pareidolia','change-moon-goddess')
addt('earthly-paradises','penglai')
addt('phantom-islands','penglai')
addt('ocean-voyagers','penglai chola-srivijaya-1025')
addt('civilising-teachers','shennong')
addt('origins-of-farming','shennong kuk-swamp natufian-culture')
addt('sleeping-heroes','yamato-takeru')
addt('shapeshifters','yamato-takeru')
addt('sacred-relics','yamato-takeru todaiji-great-buddha')
addt('rediscovered-civilisations','ajanta-caves')
addt('first-art','ajanta-caves')
addt('giant-monuments','todaiji-great-buddha')
addt('silk-road','todaiji-great-buddha')
addt('plagues-and-epidemics','todaiji-great-buddha')
addt('seeing-what-we-expect','priest-king-mohenjo-daro ta-prohm-stegosaurus')
addt('dragons-and-fossils','ta-prohm-stegosaurus')
addt('out-of-place-artifacts','ta-prohm-stegosaurus')
addt('southeast-asian-kingdoms','ta-prohm-stegosaurus chola-srivijaya-1025')
addt('trade-networks','chola-srivijaya-1025')
# batch 24 part 3 — Africa, Maya, American West, European legends
C.update({
'hannibal-alps':'history archaeology','impundulu':'myth-legend','mfecane':'history','thulamela':'archaeology history',
'tikal':'archaeology history lost-civilisations','sacred-cenote':'archaeology religion history','lost-dutchman-mine':'myth-legend history','vlad-dracula':'history myth-legend',
'mercy-brown':'history myth-legend','man-in-the-iron-mask':'history'})
addt('classical-world','hannibal-alps')
addt('tested-by-experiment','hannibal-alps')
addt('southern-africa','impundulu mfecane thulamela mapungubwe great-zimbabwe shaka-zulu tokoloshe inkanyamba rain-queen unkulunkulu nongqawuse lydenburg-heads adams-calendar san-rock-art blombos border-cave pinnacle-point taung-child')
addt('sky-beings','impundulu')
addt('giant-birds','impundulu')
addt('shapeshifters','impundulu')
addt('witch-hunts','impundulu')
addt('vampire-panics','impundulu mercy-brown vlad-dracula arnold-paole manananggal soucouyant')
addt('myths-about-history','mfecane vlad-dracula')
addt('changed-understanding','mfecane sacred-cenote')
addt('resistance-to-empire','mfecane vlad-dracula')
addt('outsider-builder-claims','thulamela')
addt('trade-networks','thulamela')
addt('rediscovered-civilisations','thulamela tikal')
addt('central-america','tikal sacred-cenote')
addt('civilisation-collapses','tikal')
addt('human-sacrifice','sacred-cenote')
addt('rain-and-drought','sacred-cenote')
addt('water-spirits','sacred-cenote')
addt('lost-treasures','lost-dutchman-mine sacred-cenote')
addt('curses-and-hauntings','lost-dutchman-mine')
addt('disappearances','lost-dutchman-mine')
addt('modern-legends','lost-dutchman-mine')
addt('native-north-america','lost-dutchman-mine')
addt('plagues-and-epidemics','mercy-brown')
addt('balkan-crossroads','vlad-dracula')
addt('holy-wars','vlad-dracula')
addt('royal-propaganda','vlad-dracula man-in-the-iron-mask')
addt('impostors-and-lost-heirs','man-in-the-iron-mask')
addt('secret-societies','man-in-the-iron-mask')
# batch 24 part 4 — modern mysteries, anomalies, hoaxes, dating science
C.update({
'princes-in-the-tower':'history','nostradamus':'history anomalies religion','rasputin-death':'history','ball-lightning':'science-cosmos anomalies',
'coso-artifact':'hoaxes anomalies','aurora-texas-1897':'aliens-ufo hoaxes','gef-talking-mongoose':'anomalies hoaxes','enfield-poltergeist':'anomalies hoaxes',
'ourang-medan':'anomalies myth-legend','radiocarbon-dating-1949':'science-cosmos archaeology'})
addt('disappearances','princes-in-the-tower')
addt('hidden-tombs','princes-in-the-tower')
addt('impostors-and-lost-heirs','princes-in-the-tower')
addt('royal-propaganda','princes-in-the-tower')
addt('prophecies','nostradamus maya-2012 sibylline-books delphi-oracle')
addt('seeing-what-we-expect','nostradamus ball-lightning')
addt('modern-legends','rasputin-death aurora-texas-1897 ourang-medan')
addt('sacred-kingship','rasputin-death')
addt('mysterious-lights','ball-lightning hessdalen-lights min-min naga-fireballs')
addt('tested-by-experiment','ball-lightning radiocarbon-dating-1949')
addt('out-of-place-artifacts','coso-artifact')
addt('hoaxes-exposed','coso-artifact aurora-texas-1897 gef-talking-mongoose enfield-poltergeist')
addt('ufo-encounters','aurora-texas-1897')
addt('mystery-airships-wave','aurora-texas-1897 mystery-airships')
addt('poltergeists','gef-talking-mongoose enfield-poltergeist belmez-faces amityville fox-sisters')
addt('haunted-houses','gef-talking-mongoose enfield-poltergeist')
addt('cryptids','gef-talking-mongoose')
addt('sea-mysteries','ourang-medan mary-celeste flying-dutchman')
addt('ghost-ships','ourang-medan mary-celeste flying-dutchman')
addt('changed-understanding','radiocarbon-dating-1949')
addt('chronology-wars','radiocarbon-dating-1949')
addt('dating-the-past','radiocarbon-dating-1949 shroud jack-hills-zircons miyake-774')
# batch 25 part 1 — sunken cities, lost lands, megalithic Europe
C.update({
'helike':'history archaeology catastrophes','pavlopetri':'archaeology history','rungholt':'history catastrophes myth-legend','vineta':'myth-legend lost-civilisations archaeology',
'lyonesse':'myth-legend lost-civilisations catastrophes','hyperborea':'myth-legend lost-civilisations','ggantija':'archaeology myth-legend','hal-saflieni-hypogeum':'archaeology religion anomalies',
'avebury':'archaeology history','silbury-hill':'archaeology anomalies'})
addt('sunken-cities','helike pavlopetri rungholt vineta lyonesse ys cantre-gwaelod kitezh sunken-dwarka thonis-heracleion')
addt('earthquake-lore','helike')
addt('divine-punishment','helike rungholt vineta')
addt('classical-world','helike hyperborea')
addt('vanished-landscapes','lyonesse pavlopetri doggerland')
addt('storms-that-changed-history','rungholt')
addt('stories-proven-true','rungholt helike')
addt('celtic-worlds','lyonesse')
addt('lost-continents','hyperborea')
addt('earthly-paradises','hyperborea')
addt('fringe-theories','hyperborea')
addt('trade-networks','vineta')
addt('giant-monuments','ggantija silbury-hill avebury')
addt('giants-and-little-people','ggantija')
addt('megalithic-europe','ggantija hal-saflieni-hypogeum avebury silbury-hill stonehenge carnac newgrange skara-brae hunebedden')
addt('underground-worlds','hal-saflieni-hypogeum')
addt('strange-sounds','hal-saflieni-hypogeum')
addt('stone-circles','avebury stonehenge')
addt('ley-lines-and-alignments','avebury ley-lines')
addt('hidden-tombs','silbury-hill')
# batch 25 part 2 — gods, dragons and spirits
C.update({
'prometheus':'myth-legend religion','medusa':'myth-legend religion','beowulf':'myth-legend history','sigurd-fafnir':'myth-legend history',
'amaterasu-cave':'myth-legend religion','yamata-no-orochi':'myth-legend religion','sun-wukong':'myth-legend religion history','jiangshi':'myth-legend',
'banshee':'myth-legend','changelings':'myth-legend history'})
addt('mastering-fire','prometheus')
addt('fire-thieves','prometheus amirani maui')
addt('caucasus-crossroads','prometheus')
addt('classical-world','prometheus medusa')
addt('petrified-beings','medusa')
addt('serpent-beings','medusa yamata-no-orochi')
addt('dragon-slayers','beowulf sigurd-fafnir yamata-no-orochi lambton-worm')
addt('lost-treasures','beowulf sigurd-fafnir')
addt('myths-about-history','beowulf sigurd-fafnir sun-wukong')
addt('sun-cults','amaterasu-cave')
addt('sacred-kingship','amaterasu-cave yamata-no-orochi')
addt('sacred-relics','amaterasu-cave yamata-no-orochi')
addt('sky-omens','amaterasu-cave')
addt('travellers-tales','sun-wukong xuanzang-journey')
addt('silk-road','sun-wukong')
addt('vampire-panics','jiangshi')
addt('celtic-worlds','banshee changelings')
addt('prophecies','banshee')
addt('hidden-peoples','changelings huldufolk')
addt('otherworld-visits','changelings')
# batch 25 part 3 — Near East, Kush, southern Africa, the Americas
C.update({
'petra':'history archaeology','palmyra-zenobia':'history archaeology','masada':'history archaeology religion','taharqa':'history archaeology religion',
'grootslang':'myth-legend anomalies','hoba-meteorite':'science-cosmos','atahualpa-cajamarca':'history','kokopelli':'myth-legend religion archaeology',
'mictlan':'myth-legend religion','ninki-nanka':'myth-legend anomalies'})
addt('wonders-of-the-world','petra')
addt('trade-networks','petra palmyra-zenobia')
addt('water-engineering','petra')
addt('lost-treasures','petra atahualpa-cajamarca grootslang')
addt('rediscovered-civilisations','petra')
addt('levant-crossroads','petra palmyra-zenobia masada')
addt('warrior-women','palmyra-zenobia')
addt('resistance-to-empire','palmyra-zenobia masada atahualpa-cajamarca')
addt('myths-about-history','masada')
addt('egypt-of-the-pharaohs','taharqa')
addt('erased-from-history','taharqa')
addt('southern-africa','grootslang hoba-meteorite')
addt('cryptids','grootslang ninki-nanka')
addt('serpent-beings','grootslang ninki-nanka')
addt('sky-stones','hoba-meteorite')
addt('andean-empires','atahualpa-cajamarca')
addt('native-north-america','kokopelli')
addt('central-america','mictlan')
addt('otherworld-visits','mictlan')
addt('water-spirits','ninki-nanka')
# batch 25 part 4 — sky-stones, impacts, contactees, sounds, coincidences, hoaxes
C.update({
'ensisheim-meteorite':'science-cosmos history','barringer-crater':'science-cosmos catastrophes','carolina-bays':'science-cosmos anomalies catastrophes','levelland-1957':'aliens-ufo anomalies',
'adamski-contactee':'aliens-ufo hoaxes religion','bloop':'anomalies science-cosmos','titanic-futility':'history anomalies catastrophes','lincoln-kennedy-coincidences':'history anomalies myth-legend',
'rennes-le-chateau':'hoaxes history religion','george-psalmanazar':'hoaxes history'})
addt('sky-stones','ensisheim-meteorite barringer-crater laigle-meteorites wolfe-creek kaali-crater')
addt('sky-omens','ensisheim-meteorite')
addt('rejected-pioneers','ensisheim-meteorite barringer-crater')
addt('changed-understanding','ensisheim-meteorite barringer-crater')
addt('cosmic-impacts','barringer-crater carolina-bays')
addt('younger-dryas-debate','carolina-bays younger-dryas')
addt('fringe-theories','carolina-bays')
addt('ufo-encounters','levelland-1957 adamski-contactee')
addt('official-ufo-investigations','levelland-1957')
addt('close-encounters','levelland-1957 adamski-contactee')
addt('contactees','adamski-contactee')
addt('hoaxes-exposed','adamski-contactee rennes-le-chateau george-psalmanazar')
addt('strange-sounds','bloop')
addt('sea-mysteries','bloop')
addt('seeing-what-we-expect','bloop lincoln-kennedy-coincidences titanic-futility')
addt('prophecies','titanic-futility')
addt('strange-coincidences','titanic-futility lincoln-kennedy-coincidences')
addt('modern-legends','lincoln-kennedy-coincidences rennes-le-chateau')
addt('secret-societies','rennes-le-chateau')
addt('lost-treasures','rennes-le-chateau')
addt('forged-documents','rennes-le-chateau george-psalmanazar')
addt('impostors-and-lost-heirs','george-psalmanazar')
addt('travellers-tales','george-psalmanazar')
# batch 26 part 1 — volcanoes, earthquakes, tsunamis and epidemics
C.update({
'laki-1783':'catastrophes science-cosmos history','event-8200':'catastrophes science-cosmos','armero-1985':'catastrophes history','messina-1908':'catastrophes history myth-legend',
'kanto-1923':'catastrophes history','tangshan-1976':'catastrophes history anomalies','smong-2004':'catastrophes history myth-legend','samalas-1257':'catastrophes science-cosmos history',
'huaynaputina-1600':'catastrophes science-cosmos history','cocoliztli-1545':'catastrophes history science-cosmos'})
addt('volcanoes-and-memory','laki-1783 armero-1985 samalas-1257 huaynaputina-1600')
addt('abrupt-climate-shocks','laki-1783 event-8200 samalas-1257 huaynaputina-1600 tambora-1815 volcanic-winter-536 younger-dryas krakatoa-1883')
addt('vanished-landscapes','event-8200')
addt('flood-myths','event-8200')
addt('changed-understanding','event-8200 samalas-1257 cocoliztli-1545')
addt('earthquake-lore','messina-1908 kanto-1923 tangshan-1976 smong-2004 namazu lisbon-1755')
addt('divine-punishment','kanto-1923 laki-1783')
addt('sky-omens','tangshan-1976')
addt('sacred-kingship','tangshan-1976')
addt('deep-oral-memory','smong-2004')
addt('tsunami-memory','smong-2004 tsunami-stones cascadia-1700 messina-1908 helike doggerland lisbon-1755')
addt('stories-proven-true','smong-2004')
addt('disasters-and-scapegoats','kanto-1923 black-death cocoliztli-1545')
addt('lost-evidence','samalas-1257')
addt('plagues-and-epidemics','cocoliztli-1545')
addt('central-america','cocoliztli-1545')
addt('andean-empires','huaynaputina-1600')
addt('island-southeast-asia','samalas-1257 smong-2004')
addt('slavic-worlds','huaynaputina-1600')
addt('rain-and-drought','cocoliztli-1545')
addt('classical-world','messina-1908')
# batch 26 part 2 — forgotten Bronze Age and island civilisations
C.update({
'shimao':'archaeology history lost-civilisations','hohokam':'archaeology history','marajoara':'archaeology history lost-civilisations','nuragic-sardinia':'archaeology history lost-civilisations',
'mont-e-prama':'archaeology history myth-legend','talaiotic-menorca':'archaeology history','elam':'history archaeology','magan':'history archaeology lost-civilisations',
'akrotiri':'archaeology catastrophes lost-civilisations','ubaid-lizard-figurines':'archaeology aliens-ufo anomalies'})
addt('rediscovered-civilisations','shimao marajoara nuragic-sardinia elam magan akrotiri hohokam')
addt('giant-monuments','shimao nuragic-sardinia')
addt('human-sacrifice','shimao')
addt('changed-understanding','shimao marajoara mont-e-prama')
addt('water-engineering','hohokam nuragic-sardinia')
addt('native-north-america','hohokam')
addt('civilisation-collapses','hohokam akrotiri')
addt('amazonian-earthworks','marajoara amazon-cities amazon-geoglyphs terra-preta fawcett-z')
addt('mediterranean-islands','nuragic-sardinia mont-e-prama talaiotic-menorca akrotiri ggantija hal-saflieni-hypogeum knossos-labyrinth thera')
addt('bronze-age-world','nuragic-sardinia mont-e-prama akrotiri elam magan')
addt('sea-peoples-question','nuragic-sardinia sea-peoples')
addt('lost-continents','nuragic-sardinia akrotiri')
addt('giants-and-little-people','mont-e-prama nuragic-sardinia')
addt('megalithic-europe','nuragic-sardinia talaiotic-menorca')
addt('ancient-astronomy','talaiotic-menorca nuragic-sardinia')
addt('iranian-worlds','elam')
addt('mesopotamia-and-anatolia','elam magan ubaid-lizard-figurines')
addt('decipherments','elam')
addt('origins-of-writing','elam')
addt('trade-networks','magan')
addt('gulf-and-indus-trade','magan dilmun lothal-dockyard indus-valley elam')
addt('volcanoes-and-memory','akrotiri')
addt('sunken-cities','akrotiri')
addt('outsider-builder-claims','ubaid-lizard-figurines')
addt('anunnaki-claims','ubaid-lizard-figurines')
addt('serpent-beings','ubaid-lizard-figurines')
addt('hoaxes-exposed','ubaid-lizard-figurines')
# batch 26 part 3 — earth-lights, official UFO studies, famous photos, SETI
C.update({
'vilas-boas-1957':'aliens-ufo anomalies','brown-mountain-lights':'anomalies myth-legend hoaxes','marfa-lights':'anomalies science-cosmos','geipan':'aliens-ufo history science-cosmos',
'project-condign':'aliens-ufo history','cometa-report':'aliens-ufo history','drake-equation':'science-cosmos aliens-ufo history','trindade-1958':'aliens-ufo anomalies hoaxes',
'mcminnville-1950':'aliens-ufo anomalies hoaxes','lead-masks-1966':'anomalies aliens-ufo history'})
addt('ufo-encounters','vilas-boas-1957 trindade-1958 mcminnville-1950 battle-of-la-1942')
addt('close-encounters','vilas-boas-1957')
addt('alien-abductions','vilas-boas-1957 betty-barney-hill travis-walton-1975 pascagoula-1973')
addt('earth-lights','brown-mountain-lights marfa-lights hessdalen-lights min-min naga-fireballs')
addt('mysterious-lights','brown-mountain-lights marfa-lights')
addt('modern-legends','brown-mountain-lights marfa-lights lead-masks-1966')
addt('seeing-what-we-expect','brown-mountain-lights marfa-lights battle-of-la-1942')
addt('tested-by-experiment','marfa-lights brown-mountain-lights')
addt('official-ufo-investigations','geipan project-condign cometa-report condon-report project-blue-book aaro-2024')
addt('cold-war-secrets','project-condign')
addt('life-beyond-earth','drake-equation fermi-paradox wow-signal')
addt('contact-attempts','drake-equation voyager-golden-record lead-masks-1966')
addt('anomalous-photos','trindade-1958 mcminnville-1950 battle-of-la-1942')
addt('hoaxes-exposed','mcminnville-1950')
addt('disappearances','lead-masks-1966')
addt('collective-experiences','battle-of-la-1942')
# batch 26 part 4 — forgeries, literary hoaxes, impostors, fake Old World inscriptions in America
C.update({
'protocols-elders-zion':'hoaxes history religion','ossian':'hoaxes history myth-legend','ern-malley':'hoaxes history','drakes-plate-of-brass':'hoaxes history archaeology',
'michigan-relics':'hoaxes archaeology','los-lunas-stone':'hoaxes archaeology anomalies','davenport-tablets':'hoaxes archaeology lost-civilisations','bat-creek-stone':'hoaxes archaeology anomalies',
'tichborne-claimant':'hoaxes history','grave-creek-stone':'hoaxes archaeology lost-civilisations'})
addt('hoaxes-exposed','protocols-elders-zion ossian ern-malley drakes-plate-of-brass michigan-relics los-lunas-stone davenport-tablets bat-creek-stone tichborne-claimant grave-creek-stone')
addt('forged-documents','protocols-elders-zion ossian drakes-plate-of-brass donation-of-constantine hitler-diaries')
addt('literary-forgeries','ossian ern-malley george-psalmanazar protocols-elders-zion hitler-diaries')
addt('suppressed-beliefs','protocols-elders-zion')
addt('disasters-and-scapegoats','protocols-elders-zion')
addt('celtic-worlds','ossian')
addt('sleeping-heroes','ossian')
addt('old-world-inscriptions-in-america','michigan-relics los-lunas-stone davenport-tablets bat-creek-stone grave-creek-stone kensington-runestone burrows-cave ogham')
addt('outsider-builder-claims','davenport-tablets grave-creek-stone michigan-relics')
addt('native-north-america','davenport-tablets grave-creek-stone bat-creek-stone')
addt('erased-from-history','davenport-tablets')
addt('myths-about-history','davenport-tablets drakes-plate-of-brass')
addt('impostors-and-lost-heirs','tichborne-claimant anna-anderson')
addt('seeing-what-we-expect','tichborne-claimant drakes-plate-of-brass ern-malley')
addt('lost-evidence','grave-creek-stone')
addt('decipherments','bat-creek-stone grave-creek-stone')
# batch 27 part 1 — Patagonia, Tierra del Fuego and the Southern Cone
C.update({
'chinchorro-mummies':'archaeology history','ten-ten-vilu':'myth-legend catastrophes religion','selknam-hain':'history religion myth-legend','caleuche':'myth-legend anomalies',
'city-of-the-caesars':'myth-legend lost-civilisations history','cueva-de-las-manos':'archaeology','jemmy-button':'history','valdivia-1960':'catastrophes history religion',
'luison':'myth-legend history','mylodon-cave':'science-cosmos archaeology anomalies','patagonian-giants':'history hoaxes myth-legend'})
addt('southern-cone','chinchorro-mummies ten-ten-vilu selknam-hain caleuche city-of-the-caesars cueva-de-las-manos jemmy-button valdivia-1960 luison mylodon-cave patagonian-giants monte-verde')
addt('patagonia-and-fuegia','ten-ten-vilu selknam-hain caleuche city-of-the-caesars cueva-de-las-manos jemmy-button mylodon-cave patagonian-giants monte-verde')
addt('mummies','chinchorro-mummies')
addt('flood-myths','ten-ten-vilu')
addt('serpent-beings','ten-ten-vilu')
addt('tsunami-memory','ten-ten-vilu valdivia-1960')
addt('earthquake-lore','ten-ten-vilu valdivia-1960')
addt('deep-oral-memory','ten-ten-vilu')
addt('secret-societies','selknam-hain caleuche')
addt('erased-from-history','selknam-hain')
addt('ghost-ships','caleuche')
addt('sea-mysteries','caleuche')
addt('shapeshifters','caleuche luison')
addt('cities-of-gold','city-of-the-caesars el-dorado paititi')
addt('lost-treasures','city-of-the-caesars')
addt('hidden-kingdoms','city-of-the-caesars')
addt('first-art','cueva-de-las-manos')
addt('first-americans','cueva-de-las-manos')
addt('travellers-tales','jemmy-button patagonian-giants city-of-the-caesars')
addt('human-sacrifice','valdivia-1960')
addt('disasters-and-scapegoats','valdivia-1960')
addt('modern-legends','luison')
addt('vanished-species','mylodon-cave')
addt('cryptids','mylodon-cave')
addt('giants-and-little-people','patagonian-giants')
addt('seeing-what-we-expect','patagonian-giants')
addt('dragons-and-fossils','patagonian-giants')
# batch 27 part 2 — the Caucasus and the Yoruba world; thunderstones
C.update({
'nart-sagas':'myth-legend','urartu':'history archaeology religion','vardzia':'history archaeology','gates-of-alexander':'myth-legend religion history',
'khazar-conversion':'history religion','oyo-empire':'history','shango':'myth-legend religion history','osun-osogbo':'religion history','thunderstones':'archaeology myth-legend science-cosmos'})
addt('caucasus-crossroads','nart-sagas urartu vardzia gates-of-alexander khazar-conversion amirani golden-fleece')
addt('steppe-empires','nart-sagas khazar-conversion scythian-amazons')
addt('scythia-to-camelot','nart-sagas arthur scythian-amazons')
addt('sleeping-heroes','nart-sagas')
addt('bronze-age-world','urartu')
addt('mesopotamia-and-anatolia','urartu')
addt('flood-myths','urartu durupinar')
addt('water-engineering','urartu vardzia')
addt('underground-worlds','vardzia derinkuyu')
addt('visionary-women','vardzia')
addt('walls-against-chaos','gates-of-alexander great-wall')
addt('prophecies','gates-of-alexander')
addt('world-ages-and-resets','gates-of-alexander')
addt('travellers-tales','gates-of-alexander')
addt('myths-about-history','gates-of-alexander')
addt('suppressed-beliefs','khazar-conversion')
addt('genetic-migrations','khazar-conversion')
addt('silk-road','khazar-conversion')
addt('yoruba-worlds','oyo-empire shango osun-osogbo')
addt('sahel-kingdoms','oyo-empire')
addt('sacred-kingship','oyo-empire shango')
addt('kings-who-became-gods','shango osiris-myth yellow-emperor')
addt('thunder-gods','shango thunderstones druk-thunder-dragon impundulu thunderbird')
addt('water-spirits','osun-osogbo')
addt('changed-understanding','thunderstones')
addt('out-of-place-artifacts','thunderstones')
addt('sky-stones','thunderstones')
# batch 27 part 3 — origins of death, the moon rabbit, first farmers, potters and dogs
C.update({
'origin-of-death-myths':'myth-legend religion','hainuwele':'myth-legend religion','moon-rabbit':'myth-legend religion science-cosmos','ohalo-ii':'archaeology science-cosmos',
'abu-hureyra':'archaeology catastrophes science-cosmos','guila-naquitz':'archaeology science-cosmos','dog-domestication':'archaeology science-cosmos','xianren-cave':'archaeology'})
addt('origin-of-death','origin-of-death-myths hainuwele unkulunkulu maui')
addt('moon-myths','moon-rabbit origin-of-death-myths kaguya-hime bakunawa')
addt('creation-myths','origin-of-death-myths hainuwele')
addt('trickster-tales','origin-of-death-myths maui moon-rabbit')
addt('island-southeast-asia','hainuwele origin-of-death-myths')
addt('human-sacrifice','hainuwele')
addt('crops-from-a-slain-body','hainuwele guila-naquitz')
addt('pareidolia','moon-rabbit')
addt('ancient-astronomy','moon-rabbit')
addt('origins-of-farming','ohalo-ii abu-hureyra guila-naquitz dog-domestication xianren-cave')
addt('changed-understanding','ohalo-ii xianren-cave guila-naquitz')
addt('younger-dryas-debate','abu-hureyra')
addt('cosmic-impacts','abu-hureyra')
addt('abrupt-climate-shocks','abu-hureyra')
addt('sunken-cities','abu-hureyra')
addt('central-america','guila-naquitz')
addt('ice-age-burials','dog-domestication')
addt('genetic-migrations','dog-domestication')
addt('ancient-technology','xianren-cave')
# batch 27 part 4 — witch trials and their sceptics; Voronezh 1989 and Ilkley Moor 1987
C.update({
'basque-witch-trials':'history religion','north-berwick-witches':'history religion','pendle-witches':'history religion','wurzburg-bamberg-witch-trials':'history religion',
'vardo-witch-trials':'history religion catastrophes','torsaker-witch-trials':'history religion','benandanti':'history religion myth-legend','voronezh-1989':'aliens-ufo anomalies history',
'ilkley-moor-1987':'aliens-ufo anomalies'})
addt('witch-hunts','basque-witch-trials north-berwick-witches pendle-witches wurzburg-bamberg-witch-trials vardo-witch-trials torsaker-witch-trials benandanti')
addt('voices-of-doubt','basque-witch-trials wurzburg-bamberg-witch-trials torsaker-witch-trials')
addt('storm-raisers','north-berwick-witches vardo-witch-trials')
addt('children-as-witnesses','pendle-witches torsaker-witch-trials voronezh-1989 salem ruwa-ariel westall-ufo')
addt('disasters-and-scapegoats','vardo-witch-trials north-berwick-witches wurzburg-bamberg-witch-trials')
addt('suppressed-beliefs','vardo-witch-trials benandanti sami-drums')
addt('knowledge-and-power','basque-witch-trials wurzburg-bamberg-witch-trials')
addt('collective-experiences','torsaker-witch-trials voronezh-1989 basque-witch-trials')
addt('seeing-what-we-expect','torsaker-witch-trials pendle-witches')
addt('altered-states','benandanti')
addt('otherworld-visits','benandanti torsaker-witch-trials')
addt('royal-propaganda','north-berwick-witches')
addt('ufo-encounters','voronezh-1989 ilkley-moor-1987')
addt('close-encounters','voronezh-1989 ilkley-moor-1987')
addt('alien-abductions','ilkley-moor-1987')
addt('anomalous-photos','ilkley-moor-1987')
addt('cold-war-secrets','voronezh-1989')
addt('time-slips','ilkley-moor-1987')
# batch 28 part 1 — falls from the sky, ghost ships, a feral child, an unsolved murder and a sideshow mermaid
C.update({
'rain-of-animals':'anomalies science-cosmos myth-legend','kentucky-meat-shower':'anomalies','spontaneous-human-combustion':'anomalies hoaxes',
'devils-sea':'anomalies hoaxes','carroll-deering':'anomalies history','baychimo':'anomalies history','victor-of-aveyron':'history science-cosmos',
'hinterkaifeck':'history anomalies','fiji-mermaid':'hoaxes myth-legend'})
addt('falls-from-the-sky','rain-of-animals kentucky-meat-shower kerala-red-rain ensisheim-meteorite laigle-meteorites')
addt('fortean-phenomena','rain-of-animals kentucky-meat-shower spontaneous-human-combustion devils-footprints ball-lightning the-hum')
addt('ghost-ships','carroll-deering baychimo')
addt('sea-mysteries','devils-sea carroll-deering baychimo')
addt('disappearances','carroll-deering devils-sea')
addt('bermuda-triangle-lore','devils-sea carroll-deering bermuda-triangle')
addt('raised-in-isolation','victor-of-aveyron')
addt('tested-by-experiment','victor-of-aveyron spontaneous-human-combustion')
addt('curses-and-hauntings','hinterkaifeck')
addt('unsolved-crimes','hinterkaifeck tamam-shud')
addt('hoaxes-exposed','fiji-mermaid')
addt('water-spirits','fiji-mermaid')
addt('arctic-peoples','baychimo')
addt('polar-mysteries','baychimo')
addt('seeing-what-we-expect','spontaneous-human-combustion rain-of-animals')
addt('moral-panics-and-warnings','spontaneous-human-combustion')
addt('showmen-and-spectacle','fiji-mermaid')
# batch 28 part 2 — UFO cases and sky events that changed minds
C.update({
'lakenheath-1956':'aliens-ufo anomalies history','exeter-1965':'aliens-ufo anomalies','gulf-breeze-1987':'aliens-ufo hoaxes',
'leonids-1833':'science-cosmos religion history','shoemaker-levy-9':'science-cosmos catastrophes','keplers-supernova':'science-cosmos history religion',
'spaghetti-tree':'hoaxes history','cold-fusion-1989':'science-cosmos hoaxes'})
addt('ufo-encounters','lakenheath-1956 exeter-1965 gulf-breeze-1987')
addt('official-ufo-investigations','lakenheath-1956 exeter-1965')
addt('radar-cases','lakenheath-1956 washington-1952 tehran-1976 jal-1628 belgian-ufo-wave nimitz-tic-tac')
addt('anomalous-photos','gulf-breeze-1987')
addt('hoaxes-exposed','gulf-breeze-1987 spaghetti-tree')
addt('sky-omens','leonids-1833 keplers-supernova')
addt('prophecies','leonids-1833')
addt('millenarian-movements','leonids-1833')
addt('cosmic-impacts','shoemaker-levy-9')
addt('scientific-revolution','keplers-supernova')
addt('changed-understanding','leonids-1833 keplers-supernova shoemaker-levy-9')
addt('media-hoaxes','spaghetti-tree great-moon-hoax war-of-the-worlds-1938')
addt('showmen-and-spectacle','spaghetti-tree great-moon-hoax')
addt('tested-by-experiment','cold-fusion-1989')
addt('rejected-pioneers','cold-fusion-1989')
addt('science-gone-wrong','cold-fusion-1989 n-rays')
# batch 28 part 3 — Africa and the Americas; Asian star and bird myths
C.update({
'bantu-expansion':'history archaeology science-cosmos','benin-walls':'history archaeology','tula-toltecs':'history archaeology myth-legend',
'el-mirador':'archaeology history','paquime':'archaeology history','manco-capac':'myth-legend history religion','coyote-trickster':'myth-legend religion',
'cowherd-weaver-girl':'myth-legend science-cosmos','garuda':'myth-legend religion'})
addt('genetic-migrations','bantu-expansion amesbury-archer')
addt('southern-africa','bantu-expansion')
addt('changed-understanding','bantu-expansion el-mirador')
addt('myths-about-history','bantu-expansion benin-walls tula-toltecs')
addt('walls-against-chaos','benin-walls great-wall sungbo-eredo')
addt('giant-monuments','benin-walls el-mirador')
addt('resistance-to-empire','benin-walls')
addt('central-america','tula-toltecs el-mirador')
addt('returning-saviours','tula-toltecs cortes-quetzalcoatl arthurs-grave-glastonbury')
addt('civilisation-collapses','tula-toltecs el-mirador paquime')
addt('lidar-discoveries','el-mirador amazon-cities ciudad-blanca')
addt('native-north-america','paquime coyote-trickster')
addt('trade-networks','paquime')
addt('andean-empires','manco-capac')
addt('founding-ancestors','manco-capac')
addt('sun-cults','manco-capac')
addt('petrified-beings','manco-capac')
addt('trickster-tales','coyote-trickster')
addt('fire-thieves','coyote-trickster')
addt('origin-of-death','coyote-trickster')
addt('ancient-astronomy','cowherd-weaver-girl dendera-zodiac')
addt('star-lore','cowherd-weaver-girl seven-sisters emu-in-the-sky leonids-1833 dendera-zodiac')
addt('giant-birds','garuda thunderbird')
addt('serpent-beings','garuda')
addt('born-from-eggs','garuda')
addt('elixirs-of-immortality','garuda')
addt('south-asian-epics','garuda')
# batch 28 part 4 — Mesopotamia and Egypt; prehistoric and medieval Britain and Europe
C.update({
'uruk':'history archaeology','merneptah-stele':'history archaeology religion','dendera-zodiac':'archaeology science-cosmos anomalies',
'hallstatt':'archaeology history','amesbury-archer':'archaeology history','seahenge':'archaeology religion','lewis-chessmen':'history archaeology',
'cerne-abbas-giant':'archaeology myth-legend','long-man-wilmington':'archaeology myth-legend','arthurs-grave-glastonbury':'history myth-legend hoaxes religion'})
addt('mesopotamia-and-anatolia','uruk')
addt('origins-of-writing','uruk')
addt('first-cities','uruk catalhoyuk caral jericho-tower')
addt('egypt-of-the-pharaohs','merneptah-stele dendera-zodiac')
addt('levant-crossroads','merneptah-stele')
addt('bible-and-archaeology','merneptah-stele tel-dan-stele mesha-stele exodus')
addt('chronology-wars','dendera-zodiac')
addt('dating-the-past','dendera-zodiac cerne-abbas-giant long-man-wilmington seahenge')
addt('celtic-worlds','hallstatt')
addt('bronze-age-world','hallstatt amesbury-archer seahenge')
addt('megalithic-europe','amesbury-archer seahenge')
addt('stone-circles','seahenge')
addt('vanished-landscapes','seahenge')
addt('world-trees','seahenge')
addt('scythia-to-camelot','arthurs-grave-glastonbury')
addt('sleeping-heroes','arthurs-grave-glastonbury')
addt('hidden-tombs','arthurs-grave-glastonbury')
addt('sacred-relics','arthurs-grave-glastonbury')
addt('hill-figures','cerne-abbas-giant long-man-wilmington uffington-white-horse')
addt('giants-and-little-people','cerne-abbas-giant long-man-wilmington')
addt('ley-lines-and-alignments','long-man-wilmington')
addt('berserkers-and-warriors','lewis-chessmen berserkers')
addt('lost-treasures','lewis-chessmen')
addt('repatriation-debates','dendera-zodiac lewis-chessmen benin-bronzes rosetta-stone')
# batch 29 (2026-11-16)
C.update({
'great-oxidation-event':'science-cosmos catastrophes','early-stromatolites':'science-cosmos','tiktaalik':'science-cosmos',
'mitochondrial-eve':'science-cosmos history religion','klasies-river':'archaeology history','diepkloof-eggshells':'archaeology history',
'mrs-ples':'archaeology science-cosmos','makapansgat-pebble':'archaeology anomalies','klerksdorp-spheres':'anomalies hoaxes lost-civilisations aliens-ufo',
'fall-of-nineveh':'history archaeology myth-legend','sennacherib-judah-701':'history archaeology religion','siloam-tunnel':'archaeology history religion',
'lilith':'myth-legend religion','battle-of-marathon':'history myth-legend','battle-of-salamis':'history','tale-of-genji':'history',
'grand-canal-china':'history archaeology','tengu':'myth-legend religion science-cosmos',
'naha-stone':'myth-legend history','uluru':'myth-legend religion history','treaty-of-waitangi':'history','isandlwana-1879':'history science-cosmos',
'hero-twins':'myth-legend religion','yggdrasil':'myth-legend religion','adamastor':'myth-legend history',
'max-headroom-1987':'history anomalies','kryptos':'history anomalies','grusch-hearing-2023':'aliens-ufo history','calvine-1990':'aliens-ufo anomalies',
'red-sprites':'science-cosmos anomalies','mpemba-effect':'science-cosmos anomalies','sailing-stones':'anomalies science-cosmos'})
addt('deep-time-earth','great-oxidation-event early-stromatolites tiktaalik')
addt('mass-extinctions','great-oxidation-event')
addt('how-life-began','great-oxidation-event early-stromatolites')
addt('changed-understanding','early-stromatolites tiktaalik mrs-ples red-sprites sailing-stones mitochondrial-eve treaty-of-waitangi')
addt('dating-the-past','early-stromatolites mrs-ples siloam-tunnel')
addt('human-origins','mitochondrial-eve klasies-river mrs-ples makapansgat-pebble')
addt('genetic-migrations','mitochondrial-eve')
addt('southern-africa','klasies-river diepkloof-eggshells mrs-ples makapansgat-pebble klerksdorp-spheres isandlwana-1879 adamastor')
addt('cradle-of-humankind','mrs-ples makapansgat-pebble taung-child little-foot homo-naledi australopithecus-sediba')
addt('first-art','diepkloof-eggshells makapansgat-pebble klasies-river')
addt('pareidolia','makapansgat-pebble')
addt('out-of-place-artifacts','klerksdorp-spheres')
addt('outsider-builder-claims','klerksdorp-spheres')
addt('seeing-what-we-expect','klerksdorp-spheres calvine-1990 sailing-stones')
addt('mesopotamia-and-anatolia','fall-of-nineveh sennacherib-judah-701 lilith')
addt('civilisation-collapses','fall-of-nineveh')
addt('myths-about-history','fall-of-nineveh battle-of-marathon battle-of-salamis naha-stone')
addt('lost-libraries','fall-of-nineveh')
addt('royal-propaganda','sennacherib-judah-701 fall-of-nineveh naha-stone')
addt('bible-and-archaeology','sennacherib-judah-701 siloam-tunnel')
addt('levant-crossroads','sennacherib-judah-701 siloam-tunnel')
addt('divine-punishment','sennacherib-judah-701 adamastor')
addt('plagues-and-epidemics','sennacherib-judah-701')
addt('water-engineering','siloam-tunnel grand-canal-china')
addt('night-demons','lilith la-llorona')
addt('suppressed-beliefs','lilith')
addt('greco-persian-wars','battle-of-marathon battle-of-salamis thermopylae')
addt('classical-world','battle-of-marathon battle-of-salamis')
addt('iranian-worlds','battle-of-marathon battle-of-salamis')
addt('knowledge-and-power','tale-of-genji kryptos')
addt('visionary-women','tale-of-genji')
addt('giant-monuments','grand-canal-china')
addt('shapeshifters','tengu')
addt('sky-omens','tengu isandlwana-1879')
addt('sky-stones','tengu')
addt('otherworld-visits','tengu hero-twins')
addt('sacred-rocks-and-mountains','uluru naha-stone tengu adamastor')
addt('sacred-kingship','naha-stone hero-twins')
addt('pacific-wayfinding','naha-stone')
addt('prophecies','naha-stone adamastor')
addt('repatriation-debates','uluru')
addt('curses-and-hauntings','uluru')
addt('deep-oral-memory','uluru')
addt('serpent-beings','uluru yggdrasil')
addt('resistance-to-empire','treaty-of-waitangi isandlwana-1879')
addt('contested-texts','treaty-of-waitangi lilith')
addt('eclipses-in-history','isandlwana-1879 haudenosaunee-eclipse ghost-dance eddington-1919 columbus-eclipse-1504')
addt('central-america','hero-twins')
addt('underground-worlds','hero-twins yggdrasil')
addt('trickster-tales','hero-twins')
addt('divine-twins','hero-twins rome-founding')
addt('world-trees','yggdrasil')
addt('creation-myths','yggdrasil')
addt('world-ages-and-resets','yggdrasil')
addt('sea-mysteries','adamastor')
addt('petrified-beings','adamastor')
addt('giants-and-little-people','adamastor')
addt('travellers-tales','adamastor')
addt('unsolved-crimes','max-headroom-1987')
addt('media-hoaxes','max-headroom-1987')
addt('modern-legends','max-headroom-1987 uluru')
addt('ciphers-and-codes','kryptos')
addt('cold-war-secrets','kryptos grusch-hearing-2023')
addt('official-ufo-investigations','grusch-hearing-2023 calvine-1990')
addt('ufo-encounters','calvine-1990')
addt('anomalous-photos','calvine-1990')
addt('lost-evidence','calvine-1990')
addt('mysterious-lights','red-sprites')
addt('stories-proven-true','red-sprites mpemba-effect sailing-stones')
addt('rejected-pioneers','mpemba-effect')
addt('tested-by-experiment','mpemba-effect sailing-stones')
addt('voices-of-doubt','mpemba-effect')
addt('fortean-phenomena','sailing-stones red-sprites')
# --- batch 30 (2026-11-17)
C.update({'penicillin-1928':'history science-cosmos','smallpox-eradication':'history science-cosmos catastrophes','mendel-peas':'science-cosmos history',
'expanding-universe-1929':'science-cosmos','pulsars-lgm-1967':'science-cosmos aliens-ufo anomalies','vera-rubin-dark-matter':'science-cosmos anomalies',
'first-exoplanet-1995':'science-cosmos aliens-ufo','human-genome-2003':'science-cosmos history','indian-ocean-tsunami-2004':'catastrophes history myth-legend',
'tohoku-2011':'catastrophes history','halifax-explosion-1917':'catastrophes history'})
addt('accidental-discoveries','penicillin-1928 pulsars-lgm-1967 wollemi-pine-1994')
addt('stories-proven-true','penicillin-1928 smallpox-eradication indian-ocean-tsunami-2004 platypus-1799 komodo-dragon-1910 wollemi-pine-1994')
addt('voices-of-doubt','penicillin-1928 mendel-peas platypus-1799')
addt('plagues-and-epidemics','smallpox-eradication penicillin-1928')
addt('deep-oral-memory','smallpox-eradication indian-ocean-tsunami-2004')
addt('rejected-pioneers','mendel-peas vera-rubin-dark-matter aristarchus-heliocentrism pulsars-lgm-1967')
addt('scientific-revolution','mendel-peas expanding-universe-1929 aristarchus-heliocentrism')
addt('changed-understanding','expanding-universe-1929 vera-rubin-dark-matter first-exoplanet-1995 human-genome-2003 mendel-peas')
addt('life-beyond-earth','pulsars-lgm-1967 first-exoplanet-1995')
addt('contact-attempts','pulsars-lgm-1967')
addt('seeing-what-we-expect','pulsars-lgm-1967 guadalupe-1531')
addt('visionary-women','pulsars-lgm-1967 vera-rubin-dark-matter enheduanna lourdes-1858')
addt('genetic-migrations','human-genome-2003')
addt('human-origins','human-genome-2003')
addt('tsunami-memory','indian-ocean-tsunami-2004 tohoku-2011')
addt('earthquake-lore','indian-ocean-tsunami-2004 tohoku-2011')
addt('nuclear-age','tohoku-2011')
addt('science-gone-wrong','tohoku-2011 halifax-explosion-1917 molasses-flood-1919')
addt('storms-that-changed-history','halifax-explosion-1917')
C.update({'hyksos':'history archaeology religion','enheduanna':'history religion archaeology','confucius':'history religion','laozi-daodejing':'history religion myth-legend',
'the-buddha':'history religion archaeology','pythagoras':'history science-cosmos myth-legend','aristarchus-heliocentrism':'science-cosmos history',
'emerald-tablet':'myth-legend religion lost-civilisations','zhang-qian':'history','lindow-man':'archaeology history','maeshowe':'archaeology science-cosmos'})
addt('egypt-of-the-pharaohs','hyksos')
addt('bible-and-archaeology','hyksos')
addt('levant-crossroads','hyksos')
addt('myths-about-history','hyksos zhang-qian')
addt('genetic-migrations','hyksos')
addt('mesopotamia-and-anatolia','enheduanna')
addt('moon-myths','enheduanna')
addt('contested-texts','enheduanna laozi-daodejing emerald-tablet guadalupe-1531')
addt('origins-of-writing','enheduanna')
addt('civilising-teachers','confucius laozi-daodejing the-buddha pythagoras emerald-tablet')
addt('knowledge-and-power','confucius emerald-tablet')
addt('kings-who-became-gods','laozi-daodejing confucius')
addt('hidden-scriptures','laozi-daodejing emerald-tablet')
addt('elixirs-of-immortality','laozi-daodejing emerald-tablet')
addt('sacred-relics','the-buddha')
addt('himalayan-kingdoms','the-buddha')
addt('dating-the-past','the-buddha lindow-man')
addt('secret-societies','pythagoras emerald-tablet')
addt('classical-world','pythagoras aristarchus-heliocentrism')
addt('ancient-astronomy','pythagoras aristarchus-heliocentrism maeshowe')
addt('star-lore','pythagoras')
addt('silk-road','zhang-qian')
addt('steppe-empires','zhang-qian')
addt('travellers-tales','zhang-qian')
addt('bog-bodies-and-offerings','lindow-man')
addt('human-sacrifice','lindow-man')
addt('celtic-worlds','lindow-man')
addt('strange-coincidences','lindow-man molasses-flood-1919')
addt('megalithic-europe','maeshowe')
addt('sun-cults','maeshowe')
addt('hidden-tombs','maeshowe')
addt('lost-treasures','maeshowe')
addt('giants-and-little-people','maeshowe')
C.update({'agartha':'myth-legend lost-civilisations anomalies','bell-witch':'myth-legend anomalies','persian-princess-2000':'hoaxes archaeology',
'guadalupe-1531':'religion history anomalies','lourdes-1858':'religion anomalies history','platypus-1799':'science-cosmos hoaxes anomalies',
'komodo-dragon-1910':'science-cosmos myth-legend anomalies','wollemi-pine-1994':'science-cosmos','moshoeshoe-thaba-bosiu':'history myth-legend',
'kaggen-mantis':'myth-legend religion','molasses-flood-1919':'catastrophes history'})
addt('underground-worlds','agartha')
addt('hidden-kingdoms','agartha')
addt('fringe-theories','agartha')
addt('lost-continents','agartha')
addt('earthly-paradises','agartha')
addt('poltergeists','bell-witch')
addt('haunted-houses','bell-witch')
addt('curses-and-hauntings','bell-witch')
addt('modern-legends','bell-witch molasses-flood-1919')
addt('hoaxes-exposed','persian-princess-2000')
addt('mummies','persian-princess-2000')
addt('unsolved-crimes','persian-princess-2000')
addt('forged-documents','persian-princess-2000')
addt('iranian-worlds','persian-princess-2000')
addt('collective-experiences','guadalupe-1531 lourdes-1858')
addt('pareidolia','guadalupe-1531')
addt('central-america','guadalupe-1531')
addt('suppressed-beliefs','guadalupe-1531')
addt('children-as-witnesses','lourdes-1858')
addt('water-spirits','lourdes-1858')
addt('tested-by-experiment','lourdes-1858')
addt('hoaxes-exposed','platypus-1799')
addt('cryptids','komodo-dragon-1910')
addt('island-southeast-asia','komodo-dragon-1910')
addt('dragons-and-fossils','komodo-dragon-1910')
addt('vanished-species','wollemi-pine-1994')
addt('southern-africa','moshoeshoe-thaba-bosiu kaggen-mantis')
addt('sacred-rocks-and-mountains','moshoeshoe-thaba-bosiu')
addt('resistance-to-empire','moshoeshoe-thaba-bosiu')
addt('founding-ancestors','moshoeshoe-thaba-bosiu')
addt('trickster-tales','kaggen-mantis')
addt('shapeshifters','kaggen-mantis')
addt('creation-myths','kaggen-mantis')
addt('first-art','kaggen-mantis')
# --- batch 31
C.update({'newton-principia-1687':'science-cosmos history','faraday-induction-1831':'science-cosmos history','telegraph-1844':'history science-cosmos',
'broad-street-cholera-1854':'history science-cosmos catastrophes','pasteur-germ-theory':'science-cosmos history','roentgen-xrays-1895':'science-cosmos history',
'curie-radioactivity':'science-cosmos history','wright-flyer-1903':'history science-cosmos','dna-double-helix-1953':'science-cosmos history',
'arpanet-1969':'history science-cosmos','crispr-2012':'science-cosmos history'})
addt('scientific-revolution','newton-principia-1687 faraday-induction-1831')
addt('scientists-and-the-occult','newton-principia-1687 emerald-tablet pythagoras faraday-induction-1831 curie-radioactivity')
addt('prophecies','newton-principia-1687')
addt('changed-understanding','newton-principia-1687 pasteur-germ-theory curie-radioactivity dna-double-helix-1953 broad-street-cholera-1854')
addt('who-got-there-first','newton-principia-1687 faraday-induction-1831 telegraph-1844 roentgen-xrays-1895 wright-flyer-1903 dna-double-helix-1953 crispr-2012')
addt('tested-by-experiment','faraday-induction-1831 pasteur-germ-theory broad-street-cholera-1854')
addt('wires-and-waves','faraday-induction-1831 telegraph-1844 arpanet-1969')
addt('ciphers-and-codes','telegraph-1844')
addt('plagues-and-epidemics','broad-street-cholera-1854 pasteur-germ-theory')
addt('rejected-pioneers','broad-street-cholera-1854 pasteur-germ-theory dna-double-helix-1953')
addt('myths-about-history','broad-street-cholera-1854 arpanet-1969 newton-principia-1687')
addt('accidental-discoveries','roentgen-xrays-1895 curie-radioactivity crispr-2012')
addt('seeing-what-we-expect','roentgen-xrays-1895')
addt('science-gone-wrong','roentgen-xrays-1895 curie-radioactivity crispr-2012')
addt('elixirs-of-immortality','curie-radioactivity')
addt('visionary-women','curie-radioactivity dna-double-helix-1953')
addt('erased-from-history','dna-double-helix-1953')
addt('ancient-flight','wright-flyer-1903')
addt('cold-war-secrets','arpanet-1969')
addt('how-life-began','dna-double-helix-1953')
addt('seeing-what-we-expect','n-rays')
addt('rejected-pioneers','semmelweis')
C.update({'enigma-bletchley':'history','hiroshima-nagasaki-1945':'history catastrophes','gagarin-1961':'history science-cosmos hoaxes',
'cuban-missile-crisis-1962':'history','apollo-13-1970':'history science-cosmos','petrov-1983':'history','challenger-1986':'history catastrophes science-cosmos',
'hiv-aids':'history catastrophes science-cosmos hoaxes','covid-19-pandemic':'history catastrophes science-cosmos','antonine-plague':'history catastrophes religion',
'polio-vaccine-1955':'history science-cosmos'})
addt('ciphers-and-codes','enigma-bletchley')
addt('secrets-kept-for-decades','enigma-bletchley petrov-1983 cuban-missile-crisis-1962 trinity-1945')
addt('myths-about-history','enigma-bletchley apollo-13-1970')
addt('erased-from-history','enigma-bletchley')
addt('nuclear-age','hiroshima-nagasaki-1945 cuban-missile-crisis-1962 petrov-1983')
addt('near-misses','cuban-missile-crisis-1962 petrov-1983 apollo-13-1970')
addt('cold-war-secrets','cuban-missile-crisis-1962 petrov-1983 gagarin-1961 hiv-aids')
addt('space-race','gagarin-1961 apollo-13-1970 challenger-1986')
addt('hoaxes-exposed','gagarin-1961')
addt('strange-coincidences','apollo-13-1970 hiroshima-nagasaki-1945')
addt('science-gone-wrong','challenger-1986 polio-vaccine-1955')
addt('voices-of-doubt','challenger-1986')
addt('plagues-and-epidemics','hiv-aids covid-19-pandemic antonine-plague polio-vaccine-1955')
addt('disasters-and-scapegoats','hiv-aids covid-19-pandemic antonine-plague')
addt('southern-africa','hiv-aids covid-19-pandemic')
addt('rumour-and-disinformation','hiv-aids covid-19-pandemic polio-vaccine-1955 gagarin-1961')
addt('divine-punishment','antonine-plague')
addt('classical-world','antonine-plague')
addt('prophecies','antonine-plague')
C.update({'orpheus-eurydice':'myth-legend religion archaeology','persephone-demeter':'myth-legend religion','pandoras-jar':'myth-legend religion',
'labours-of-heracles':'myth-legend religion','odyssey-homer':'myth-legend history science-cosmos','daedalus-icarus':'myth-legend science-cosmos',
'cassandra':'myth-legend','oedipus':'myth-legend','sisyphus':'myth-legend religion','garden-of-eden':'myth-legend religion lost-civilisations',
'lake-fundudzi':'myth-legend religion'})
addt('classical-world','orpheus-eurydice persephone-demeter pandoras-jar labours-of-heracles odyssey-homer daedalus-icarus cassandra oedipus sisyphus')
addt('otherworld-visits','orpheus-eurydice persephone-demeter labours-of-heracles odyssey-homer sisyphus')
addt('descents-to-the-underworld','orpheus-eurydice persephone-demeter descent-of-inanna izanagi-izanami labours-of-heracles odyssey-homer sisyphus mictlan')
addt('dont-look-back','orpheus-eurydice izanagi-izanami')
addt('hidden-scriptures','orpheus-eurydice')
addt('origin-of-death','orpheus-eurydice garden-of-eden sisyphus pandoras-jar')
addt('rain-and-drought','persephone-demeter lake-fundudzi')
addt('first-woman-myths','pandoras-jar garden-of-eden mitochondrial-eve')
addt('fire-thieves','pandoras-jar')
addt('dragon-slayers','labours-of-heracles')
addt('phantom-islands','labours-of-heracles')
addt('lost-continents','labours-of-heracles')
addt('ocean-voyagers','odyssey-homer')
addt('eclipses-in-history','odyssey-homer')
addt('giants-and-little-people','odyssey-homer')
addt('ancient-flight','daedalus-icarus')
addt('automata-and-robots','daedalus-icarus')
addt('tested-by-experiment','daedalus-icarus')
addt('prophecies','cassandra oedipus')
addt('voices-of-doubt','cassandra')
addt('trickster-tales','sisyphus')
addt('earthly-paradises','garden-of-eden')
addt('vanished-landscapes','garden-of-eden')
addt('serpent-beings','garden-of-eden lake-fundudzi')
addt('southern-africa','lake-fundudzi')
addt('water-spirits','lake-fundudzi')
addt('divine-punishment','lake-fundudzi garden-of-eden')
addt('sunken-cities','lake-fundudzi')
addt('giants-and-little-people','cyclops-dwarf-elephants')
# --- batch 32 part 1
C.update({'magna-carta-1215':'history','ninety-five-theses-1517':'history religion','magellan-elcano-1519':'history science-cosmos',
'french-revolution-1789':'history','watt-steam-engine':'history science-cosmos','meiji-restoration-1868':'history myth-legend',
'einstein-1905':'science-cosmos history','salt-march-1930':'history','partition-of-india-1947':'history catastrophes',
'berlin-wall-1989':'history','end-of-apartheid-1994':'history anomalies'})
addt('myths-about-history','magna-carta-1215 ninety-five-theses-1517 french-revolution-1789 watt-steam-engine')
addt('changed-understanding','magna-carta-1215 einstein-1905')
addt('knowledge-and-power','ninety-five-theses-1517 magna-carta-1215')
addt('holy-wars','ninety-five-theses-1517')
addt('contested-texts','ninety-five-theses-1517')
addt('ocean-voyagers','magellan-elcano-1519')
addt('who-got-there-first','magellan-elcano-1519 watt-steam-engine einstein-1905')
addt('time-slips','magellan-elcano-1519')
addt('strange-coincidences','magellan-elcano-1519')
addt('rumour-and-disinformation','french-revolution-1789 end-of-apartheid-1994')
addt('moral-panics-and-warnings','french-revolution-1789')
addt('ancient-technology','watt-steam-engine')
addt('scientific-revolution','watt-steam-engine einstein-1905')
addt('sky-omens','meiji-restoration-1868')
addt('sleeping-heroes','meiji-restoration-1868')
addt('returning-saviours','meiji-restoration-1868')
addt('rejected-pioneers','einstein-1905')
addt('resistance-to-empire','salt-march-1930 partition-of-india-1947 end-of-apartheid-1994 french-revolution-1789')
addt('disasters-and-scapegoats','partition-of-india-1947')
addt('cold-war-secrets','berlin-wall-1989')
addt('walls-against-chaos','berlin-wall-1989')
addt('near-misses','berlin-wall-1989 end-of-apartheid-1994')
addt('southern-africa','end-of-apartheid-1994')
addt('seeing-what-we-expect','end-of-apartheid-1994')
addt('collective-experiences','end-of-apartheid-1994 french-revolution-1789')
# --- batch 32 part 2
C.update({'thor-mjolnir':'myth-legend religion archaeology','loki-bound':'myth-legend religion catastrophes','weighing-of-the-heart':'myth-legend religion archaeology',
'kalki':'myth-legend religion','jonah-great-fish':'myth-legend religion hoaxes archaeology','momotaro':'myth-legend history','glooscap':'myth-legend',
'spider-grandmother':'myth-legend religion','pachamama':'myth-legend religion','coatlicue':'myth-legend religion archaeology','mwindo-epic':'myth-legend',
'nanabozho':'myth-legend'})
addt('thunder-gods','thor-mjolnir')
addt('serpent-beings','thor-mjolnir loki-bound coatlicue')
addt('dragon-slayers','thor-mjolnir mwindo-epic')
addt('world-ages-and-resets','thor-mjolnir loki-bound kalki spider-grandmother')
addt('trickster-tales','loki-bound nanabozho glooscap')
addt('shapeshifters','loki-bound nanabozho glooscap')
addt('earthquake-lore','loki-bound')
addt('fire-thieves','loki-bound')
addt('egypt-of-the-pharaohs','weighing-of-the-heart')
addt('otherworld-visits','weighing-of-the-heart mwindo-epic')
addt('descents-to-the-underworld','weighing-of-the-heart mwindo-epic spider-grandmother')
addt('returning-saviours','kalki')
addt('prophecies','kalki')
addt('south-asian-epics','kalki')
addt('bible-and-archaeology','jonah-great-fish')
addt('hoaxes-exposed','jonah-great-fish')
addt('mesopotamia-and-anatolia','jonah-great-fish')
addt('storm-raisers','jonah-great-fish')
addt('abandoned-babies','momotaro mwindo-epic')
addt('royal-propaganda','momotaro')
addt('myths-about-history','momotaro')
addt('native-north-america','glooscap spider-grandmother nanabozho')
addt('petrified-beings','glooscap nanabozho')
addt('civilising-teachers','glooscap spider-grandmother nanabozho')
addt('underground-worlds','spider-grandmother')
addt('sacred-rocks-and-mountains','spider-grandmother pachamama nanabozho')
addt('andean-empires','pachamama')
addt('suppressed-beliefs','pachamama coatlicue')
addt('rain-and-drought','pachamama')
addt('central-america','coatlicue')
addt('sun-cults','coatlicue')
addt('moon-myths','coatlicue')
addt('star-lore','coatlicue')
addt('stories-proven-true','coatlicue')
addt('lost-evidence','coatlicue')
addt('flood-myths','nanabozho')
addt('creation-myths','nanabozho spider-grandmother')
addt('lost-treasures','nanabozho')
# --- batch 32 part 3
C.update({'patience-worth':'anomalies','amelia-earhart-1937':'history anomalies','hindenburg-1937':'history catastrophes','san-francisco-1906':'history catastrophes science-cosmos',
'mount-st-helens-1980':'catastrophes science-cosmos myth-legend','db-cooper-1971':'history anomalies','black-shuck-1577':'anomalies myth-legend religion',
'lusitania-1915':'history catastrophes','zodiac-killer':'history anomalies','jack-the-ripper-1888':'history hoaxes'})
addt('altered-states','patience-worth')
addt('visionary-women','patience-worth')
addt('scientists-and-the-occult','patience-worth')
addt('contested-texts','patience-worth')
addt('disappearances','amelia-earhart-1937 db-cooper-1971')
addt('lost-evidence','amelia-earhart-1937')
addt('anomalous-photos','amelia-earhart-1937')
addt('science-gone-wrong','hindenburg-1937')
addt('wires-and-waves','hindenburg-1937')
addt('earthquake-lore','san-francisco-1906')
addt('changed-understanding','san-francisco-1906 mount-st-helens-1980')
addt('secrets-kept-for-decades','san-francisco-1906 lusitania-1915')
addt('volcanoes-and-memory','mount-st-helens-1980')
addt('deep-oral-memory','mount-st-helens-1980')
addt('petrified-beings','mount-st-helens-1980')
addt('native-north-america','mount-st-helens-1980')
addt('pacific-northwest','mount-st-helens-1980')
addt('unsolved-crimes','db-cooper-1971 zodiac-killer jack-the-ripper-1888')
addt('modern-legends','db-cooper-1971 black-shuck-1577')
addt('cryptids','black-shuck-1577')
addt('storm-raisers','black-shuck-1577')
addt('fortean-phenomena','black-shuck-1577')
addt('curses-and-hauntings','black-shuck-1577')
addt('sea-mysteries','lusitania-1915')
addt('rumour-and-disinformation','lusitania-1915 jack-the-ripper-1888')
addt('ciphers-and-codes','zodiac-killer')
addt('media-hoaxes','jack-the-ripper-1888')
addt('moral-panics-and-warnings','jack-the-ripper-1888')
# --- 2026-11-20 merge of duplicate pairs (see merged.py)
C['kecksburg-1965']='aliens-ufo anomalies history'
addt('anomalous-photos','battle-of-la-1942')
# --- batch 33 part 1 (2026-11-20): Neolithic and Bronze Age worlds
# (hal-saflieni-hypogeum, nuragic-sardinia and lake-mungo already existed; they only gain threads here)
C.update({'nevali-cori':'archaeology history religion','durrington-walls':'archaeology history','banpo':'archaeology history',
'talheim-death-pit':'archaeology history','ness-of-brodgar':'archaeology history religion',
'yamnaya-steppe':'archaeology history science-cosmos','taosi-observatory':'archaeology science-cosmos history','dholavira':'archaeology history',
'watson-brake':'archaeology history'})
addt('gobekli-cluster','nevali-cori')
addt('first-art','nevali-cori ness-of-brodgar banpo')
addt('origins-of-farming','nevali-cori banpo talheim-death-pit')
addt('vanished-landscapes','nevali-cori')
addt('mesopotamia-and-anatolia','nevali-cori')
addt('stone-circles','durrington-walls ness-of-brodgar')
addt('megalithic-europe','durrington-walls ness-of-brodgar hal-saflieni-hypogeum nuragic-sardinia')
addt('ancient-astronomy','durrington-walls taosi-observatory')
addt('sun-cults','durrington-walls taosi-observatory')
addt('giant-monuments','durrington-walls watson-brake nuragic-sardinia')
addt('myths-about-history','banpo')
addt('changed-understanding','banpo talheim-death-pit watson-brake lake-mungo yamnaya-steppe')
addt('prehistoric-violence','talheim-death-pit')
addt('mediterranean-islands','hal-saflieni-hypogeum nuragic-sardinia')
addt('underground-worlds','hal-saflieni-hypogeum')
addt('strange-sounds','hal-saflieni-hypogeum')
addt('lost-evidence','hal-saflieni-hypogeum')
addt('genetic-migrations','yamnaya-steppe')
addt('steppe-empires','yamnaya-steppe')
addt('ancestral-homelands','yamnaya-steppe')
addt('origins-of-writing','taosi-observatory dholavira')
addt('first-cities','taosi-observatory dholavira')
addt('water-engineering','dholavira')
addt('earthquake-lore','dholavira')
addt('gulf-and-indus-trade','dholavira')
addt('decipherments','dholavira')
addt('sea-peoples-question','nuragic-sardinia')
addt('bronze-age-world','nuragic-sardinia')
addt('native-north-america','watson-brake')
addt('hunter-gatherer-monuments','watson-brake')
addt('ice-age-burials','lake-mungo')
addt('repatriation-debates','lake-mungo')
addt('dating-the-past','lake-mungo watson-brake')
# --- batch 33 part 2 (2026-11-20): the Roman and late-antique world and its edges
C.update({'boudican-revolt':'history archaeology','hadrians-wall':'history archaeology','vindolanda-tablets':'history archaeology',
'plague-of-cyprian':'history catastrophes religion','cai-lun-paper':'history science-cosmos','council-of-nicaea':'history religion',
'apollonius-of-tyana':'history religion myth-legend','simon-magus':'religion myth-legend','thomas-in-india':'religion history myth-legend',
'lady-of-cao':'archaeology history','attila-the-hun':'history myth-legend','sack-of-rome-410':'history catastrophes'})
addt('resistance-to-empire','boudican-revolt')
addt('warrior-women','boudican-revolt lady-of-cao')
addt('classical-world','boudican-revolt hadrians-wall vindolanda-tablets plague-of-cyprian council-of-nicaea apollonius-of-tyana sack-of-rome-410')
addt('celtic-worlds','boudican-revolt')
addt('hidden-tombs','boudican-revolt attila-the-hun sack-of-rome-410')
addt('walls-against-chaos','hadrians-wall')
addt('giant-monuments','hadrians-wall')
addt('myths-about-history','hadrians-wall council-of-nicaea cai-lun-paper')
addt('ordinary-lives','vindolanda-tablets')
addt('visionary-women','vindolanda-tablets')
addt('origins-of-writing','vindolanda-tablets cai-lun-paper')
addt('stories-proven-true','vindolanda-tablets thomas-in-india')
addt('plagues-and-epidemics','plague-of-cyprian')
addt('disasters-and-scapegoats','plague-of-cyprian sack-of-rome-410')
addt('who-got-there-first','cai-lun-paper')
addt('changed-understanding','cai-lun-paper')
addt('kings-who-became-gods','cai-lun-paper')
addt('silk-road','cai-lun-paper thomas-in-india')
addt('knowledge-and-power','council-of-nicaea')
addt('contested-texts','council-of-nicaea apollonius-of-tyana')
addt('suppressed-beliefs','council-of-nicaea simon-magus')
addt('hidden-scriptures','simon-magus thomas-in-india')
addt('miracle-workers','apollonius-of-tyana simon-magus')
addt('travellers-tales','apollonius-of-tyana thomas-in-india')
addt('ancient-flight','simon-magus')
addt('seeing-what-we-expect','simon-magus')
addt('ocean-voyagers','thomas-in-india')
addt('andean-empires','lady-of-cao')
addt('mummies','lady-of-cao')
addt('sacred-kingship','lady-of-cao')
addt('human-sacrifice','lady-of-cao')
addt('steppe-empires','attila-the-hun')
addt('lost-treasures','attila-the-hun sack-of-rome-410')
addt('civilisation-collapses','sack-of-rome-410')
addt('sacred-relics','thomas-in-india')
# --- batch 33 part 3 (2026-11-20): modern myths, doomsdays, pathological science and folklore
C.update({'georgia-guidestones':'history anomalies','montauk-project':'hoaxes aliens-ufo anomalies','dogu-figurines':'archaeology aliens-ufo religion',
'polywater':'science-cosmos hoaxes history','planet-vulcan':'science-cosmos history','nibiru-cataclysm':'hoaxes science-cosmos aliens-ufo',
'y2k-bug':'history science-cosmos','owlman-1976':'anomalies hoaxes myth-legend','men-in-black':'aliens-ufo myth-legend hoaxes',
'slender-man':'myth-legend hoaxes history','heitsi-eibib':'myth-legend religion','lost-city-kalahari':'lost-civilisations hoaxes history',
'kruger-millions':'history myth-legend','daedalus-sea-serpent':'anomalies myth-legend history',
'aswang':'myth-legend history','tikbalang':'myth-legend'})
addt('doomsday-dates','georgia-guidestones nibiru-cataclysm y2k-bug maya-2012')
addt('ancient-astronomy','georgia-guidestones')
addt('cold-war-secrets','georgia-guidestones montauk-project polywater')
addt('secret-societies','georgia-guidestones')
addt('modern-legends','montauk-project men-in-black slender-man owlman-1976 kruger-millions')
addt('time-slips','montauk-project')
addt('fringe-theories','montauk-project nibiru-cataclysm')
addt('outsider-builder-claims','dogu-figurines lost-city-kalahari')
addt('sky-beings','dogu-figurines')
addt('seeing-what-we-expect','dogu-figurines planet-vulcan lost-city-kalahari daedalus-sea-serpent owlman-1976')
addt('first-art','dogu-figurines')
addt('pathological-science','polywater planet-vulcan n-rays cold-fusion-1989 martian-canals')
addt('science-gone-wrong','polywater')
addt('tested-by-experiment','polywater planet-vulcan')
addt('changed-understanding','planet-vulcan')
addt('phantom-planets','planet-vulcan nibiru-cataclysm')
addt('millenarian-movements','nibiru-cataclysm')
addt('prophecies','nibiru-cataclysm')
addt('anunnaki-claims','nibiru-cataclysm')
addt('contactees','nibiru-cataclysm')
addt('rumour-and-disinformation','nibiru-cataclysm men-in-black aswang')
addt('near-misses','y2k-bug')
addt('wires-and-waves','y2k-bug')
addt('cryptids','owlman-1976 daedalus-sea-serpent')
addt('giant-birds','owlman-1976')
addt('hoaxes-exposed','owlman-1976 men-in-black slender-man')
addt('ufo-encounters','men-in-black')
addt('media-hoaxes','slender-man')
addt('moral-panics-and-warnings','slender-man')
addt('internet-folklore','slender-man nibiru-cataclysm')
addt('southern-africa','heitsi-eibib lost-city-kalahari kruger-millions')
addt('trickster-tales','heitsi-eibib tikbalang')
addt('shapeshifters','heitsi-eibib aswang')
addt('sacred-rocks-and-mountains','heitsi-eibib')
addt('origin-of-death','heitsi-eibib')
addt('hidden-tombs','heitsi-eibib')
addt('lost-civilisations','lost-city-kalahari')
addt('showmen-and-spectacle','lost-city-kalahari owlman-1976')
addt('travellers-tales','lost-city-kalahari daedalus-sea-serpent')
addt('pareidolia','lost-city-kalahari')
addt('lost-treasures','kruger-millions')
addt('sea-mysteries','daedalus-sea-serpent')
addt('serpent-beings','daedalus-sea-serpent')
addt('night-demons','aswang')
addt('vampire-panics','aswang')
addt('island-southeast-asia','aswang tikbalang')
# --- batch 34 part 1 (2026-11-21): deep prehistory and the Bronze/Iron Age
C.update({'kabwe-skull':'science-cosmos archaeology history','sibudu-cave':'archaeology science-cosmos','lion-cavern-ngwenya':'archaeology history',
'nataruk-massacre':'archaeology history','red-deer-cave-people':'archaeology science-cosmos anomalies','calanais-stones':'archaeology myth-legend',
'egtved-girl':'archaeology history','mitanni-indo-aryan-gods':'history religion archaeology','gordion-midas':'myth-legend history archaeology',
'croesus-lydian-coins':'history archaeology myth-legend','pazyryk-burials':'archaeology history','linear-b-decipherment':'history archaeology'})
addt('human-origins','kabwe-skull red-deer-cave-people sibudu-cave')
addt('southern-africa','kabwe-skull sibudu-cave lion-cavern-ngwenya')
addt('repatriation-debates','kabwe-skull')
addt('changed-understanding','kabwe-skull red-deer-cave-people linear-b-decipherment egtved-girl')
addt('dating-the-past','kabwe-skull lion-cavern-ngwenya egtved-girl gordion-midas')
addt('ancient-technology','sibudu-cave lion-cavern-ngwenya')
addt('first-art','lion-cavern-ngwenya')
addt('prehistoric-violence','nataruk-massacre jebel-sahaba talheim-death-pit')
addt('denisovan-world','red-deer-cave-people')
addt('genetic-migrations','red-deer-cave-people egtved-girl mitanni-indo-aryan-gods')
addt('stone-circles','calanais-stones')
addt('megalithic-europe','calanais-stones')
addt('ancient-astronomy','calanais-stones')
addt('moon-myths','calanais-stones')
addt('petrified-beings','calanais-stones')
addt('celtic-worlds','calanais-stones')
addt('bronze-age-world','egtved-girl mitanni-indo-aryan-gods linear-b-decipherment')
addt('trade-networks','egtved-girl croesus-lydian-coins pazyryk-burials')
addt('mesopotamia-and-anatolia','mitanni-indo-aryan-gods gordion-midas croesus-lydian-coins')
addt('south-asian-epics','mitanni-indo-aryan-gods')
addt('cities-of-gold','gordion-midas croesus-lydian-coins')
addt('hidden-tombs','gordion-midas')
addt('myths-about-history','gordion-midas croesus-lydian-coins')
addt('prophecies','croesus-lydian-coins')
addt('classical-world','croesus-lydian-coins')
addt('steppe-empires','pazyryk-burials')
addt('mongolia-and-siberia','pazyryk-burials')
addt('mummies','pazyryk-burials')
addt('silk-road','pazyryk-burials')
addt('decipherments','linear-b-decipherment')
addt('origins-of-writing','linear-b-decipherment')
# --- batch 34 part 2 (2026-11-21): the early medieval world and its legends; lost tribes and lost oases
C.update({'sri-maha-bodhi':'religion history','baekje-incense-burner':'archaeology history religion','wu-zetian':'history','an-lushan-rebellion':'history catastrophes',
'charlemagne':'history myth-legend','norse-greenland':'history archaeology lost-civilisations','huanchaquito-las-llamas':'archaeology religion catastrophes',
'ten-lost-tribes':'religion history myth-legend','lemba-ngoma':'history religion science-cosmos','city-of-ys':'myth-legend catastrophes',
'zerzura':'myth-legend lost-civilisations history','gumiho':'myth-legend'})
addt('sacred-relics','sri-maha-bodhi lemba-ngoma')
addt('south-asian-epics','sri-maha-bodhi')
addt('water-engineering','sri-maha-bodhi')
addt('korean-kingdoms','baekje-incense-burner gumiho')
addt('elixirs-of-immortality','baekje-incense-burner')
addt('lost-treasures','baekje-incense-burner zerzura')
addt('visionary-women','wu-zetian')
addt('sacred-kingship','wu-zetian charlemagne')
addt('royal-propaganda','wu-zetian')
addt('hidden-tombs','wu-zetian charlemagne')
addt('silk-road','an-lushan-rebellion')
addt('civilisation-collapses','an-lushan-rebellion norse-greenland')
addt('steppe-empires','an-lushan-rebellion')
addt('sleeping-heroes','charlemagne')
addt('myths-about-history','charlemagne ten-lost-tribes')
addt('arctic-peoples','norse-greenland')
addt('abrupt-climate-shocks','norse-greenland huanchaquito-las-llamas')
addt('who-got-there-first','norse-greenland')
addt('disappearances','norse-greenland ten-lost-tribes')
addt('human-sacrifice','huanchaquito-las-llamas')
addt('andean-empires','huanchaquito-las-llamas')
addt('rain-and-drought','huanchaquito-las-llamas')
addt('bible-and-archaeology','ten-lost-tribes')
addt('levant-crossroads','ten-lost-tribes')
addt('returning-saviours','ten-lost-tribes')
addt('genetic-migrations','ten-lost-tribes lemba-ngoma')
addt('lost-tribes','ten-lost-tribes lemba-ngoma kaifeng-jews')
addt('ancestral-homelands','lemba-ngoma ten-lost-tribes')
addt('southern-africa','lemba-ngoma')
addt('sacred-vessels','lemba-ngoma ark-covenant')
addt('tested-by-experiment','lemba-ngoma')
addt('sunken-cities','city-of-ys')
addt('divine-punishment','city-of-ys')
addt('celtic-worlds','city-of-ys')
addt('water-spirits','city-of-ys')
addt('vanished-landscapes','city-of-ys')
addt('cities-of-gold','zerzura')
addt('travellers-tales','zerzura')
addt('hidden-kingdoms','zerzura')
addt('shapeshifters','gumiho')
addt('night-demons','gumiho')
# --- batch 34 part 3 (2026-11-21): spirits and demons, UFO religions, Nazi-occult myths, modern legends and mysteries
C.update({'adze-firefly-vampire':'myth-legend','rakshasa':'myth-legend religion','sodder-children':'history anomalies',
'billy-meier':'aliens-ufo hoaxes','raelism':'aliens-ufo religion','heavens-gate-1997':'aliens-ufo religion history','aetherius-society':'aliens-ufo religion',
'vril-coming-race':'hoaxes lost-civilisations history','die-glocke':'hoaxes anomalies history','akakor-tatunca-nara':'hoaxes lost-civilisations history',
'kuchisake-onna':'myth-legend history','abiku-ogbanje':'myth-legend religion','curupira':'myth-legend','dulce-base':'aliens-ufo hoaxes'})
addt('vampire-panics','adze-firefly-vampire')
addt('night-demons','adze-firefly-vampire rakshasa kuchisake-onna')
addt('witch-hunts','adze-firefly-vampire')
addt('shapeshifters','adze-firefly-vampire rakshasa')
addt('south-asian-epics','rakshasa')
addt('disappearances','sodder-children akakor-tatunca-nara')
addt('unsolved-crimes','sodder-children akakor-tatunca-nara')
addt('modern-legends','sodder-children kuchisake-onna dulce-base die-glocke')
addt('contactees','billy-meier raelism aetherius-society heavens-gate-1997 adamski-contactee')
addt('anomalous-photos','billy-meier')
addt('hoaxes-exposed','billy-meier akakor-tatunca-nara')
addt('sky-beings','raelism aetherius-society heavens-gate-1997')
addt('anunnaki-claims','raelism')
addt('millenarian-movements','raelism heavens-gate-1997 aetherius-society')
addt('sky-omens','heavens-gate-1997')
addt('internet-folklore','heavens-gate-1997')
addt('sacred-rocks-and-mountains','aetherius-society')
addt('underground-worlds','vril-coming-race dulce-base akakor-tatunca-nara')
addt('secret-societies','vril-coming-race')
addt('literary-forgeries','vril-coming-race')
addt('fringe-theories','vril-coming-race die-glocke')
addt('cold-war-secrets','dulce-base')
addt('rumour-and-disinformation','dulce-base die-glocke kuchisake-onna')
addt('ancient-technology','die-glocke')
addt('lost-civilisations','akakor-tatunca-nara vril-coming-race')
addt('amazonian-earthworks','akakor-tatunca-nara')
addt('impostors-and-lost-heirs','akakor-tatunca-nara')
addt('monster-panics','kuchisake-onna')
addt('children-as-witnesses','kuchisake-onna')
addt('yoruba-worlds','abiku-ogbanje')
addt('origin-of-death','abiku-ogbanje')
addt('plagues-and-epidemics','abiku-ogbanje adze-firefly-vampire')
addt('trickster-tales','curupira')
addt('giants-and-little-people','curupira')
addt('southern-cone','curupira')
addt('ufo-encounters','dulce-base')
# --- batch 35 part 1 (2026-11-22): Neanderthal burials, Mesolithic and drowned Neolithic sites, Iron Age temples and graves, steppe and Silk Road peoples, al-Andalus
C.update({'shanidar-flower-burial':'archaeology science-cosmos religion','star-carr':'archaeology religion','atlit-yam':'archaeology catastrophes lost-civilisations',
'ain-dara-footprints':'archaeology religion myth-legend anomalies','vix-grave':'archaeology history','xiongnu':'history archaeology','kushan-kanishka':'history religion archaeology',
'sogdian-merchants':'history archaeology','al-andalus-cordoba':'history religion','boskop-man':'science-cosmos archaeology hoaxes'})
addt('human-origins','shanidar-flower-burial boskop-man')
addt('changed-understanding','shanidar-flower-burial boskop-man al-andalus-cordoba star-carr')
addt('seeing-what-we-expect','shanidar-flower-burial boskop-man')
addt('altered-states','star-carr')
addt('shapeshifters','star-carr')
addt('vanished-landscapes','star-carr atlit-yam')
addt('sunken-cities','atlit-yam')
addt('tsunami-memory','atlit-yam')
addt('plagues-and-epidemics','atlit-yam')
addt('stone-circles','atlit-yam')
addt('levant-crossroads','atlit-yam ain-dara-footprints')
addt('giants-and-little-people','ain-dara-footprints')
addt('bible-and-archaeology','ain-dara-footprints')
addt('thunder-gods','ain-dara-footprints')
addt('celtic-worlds','vix-grave')
addt('trade-networks','vix-grave sogdian-merchants kushan-kanishka')
addt('hidden-tombs','vix-grave')
addt('warrior-women','vix-grave')
addt('steppe-empires','xiongnu kushan-kanishka')
addt('mongolia-and-siberia','xiongnu')
addt('walls-against-chaos','xiongnu')
addt('silk-road','xiongnu kushan-kanishka sogdian-merchants')
addt('genetic-migrations','xiongnu')
addt('iranian-worlds','kushan-kanishka sogdian-merchants')
addt('decipherments','kushan-kanishka')
addt('ordinary-lives','sogdian-merchants')
addt('myths-about-history','al-andalus-cordoba')
addt('holy-wars','al-andalus-cordoba')
addt('knowledge-and-power','al-andalus-cordoba')
addt('southern-africa','boskop-man')
addt('lost-civilisations','boskop-man')
addt('cradle-of-humankind','boskop-man')
# --- batch 35 part 2 (2026-11-22): the early-modern world 1500-1850 (slave trade, Potosí, Thirty Years' War, tulips, Great Fire, South Sea Bubble, sakoku, Cook, Opium Wars, Great Trek)
C.update({'atlantic-slave-trade':'history','potosi-silver':'history catastrophes','defenestration-thirty-years-war':'history religion catastrophes','tulip-mania-1637':'history hoaxes',
'great-fire-of-london-1666':'history catastrophes','south-sea-bubble-1720':'history','sakoku-closed-japan':'history','cook-terra-australis-lono':'history myth-legend religion',
'first-opium-war':'history','great-trek-1836':'history religion myth-legend'})
addt('ocean-voyagers','atlantic-slave-trade cook-terra-australis-lono')
addt('trade-networks','atlantic-slave-trade potosi-silver south-sea-bubble-1720 first-opium-war sakoku-closed-japan')
addt('resistance-to-empire','atlantic-slave-trade first-opium-war')
addt('changed-understanding','atlantic-slave-trade tulip-mania-1637 sakoku-closed-japan defenestration-thirty-years-war')
addt('cities-of-gold','potosi-silver')
addt('andean-empires','potosi-silver')
addt('holy-wars','defenestration-thirty-years-war')
addt('miracle-workers','defenestration-thirty-years-war')
addt('myths-about-history','defenestration-thirty-years-war tulip-mania-1637 great-trek-1836 cook-terra-australis-lono')
addt('collective-experiences','tulip-mania-1637 south-sea-bubble-1720')
addt('seeing-what-we-expect','tulip-mania-1637')
addt('disasters-and-scapegoats','great-fire-of-london-1666')
addt('rumour-and-disinformation','great-fire-of-london-1666')
addt('plagues-and-epidemics','great-fire-of-london-1666')
addt('scientists-and-the-occult','south-sea-bubble-1720')
addt('knowledge-and-power','sakoku-closed-japan first-opium-war')
addt('suppressed-beliefs','sakoku-closed-japan')
addt('lost-continents','cook-terra-australis-lono')
addt('phantom-islands','cook-terra-australis-lono')
addt('pacific-wayfinding','cook-terra-australis-lono')
addt('returning-saviours','cook-terra-australis-lono')
addt('kings-who-became-gods','cook-terra-australis-lono')
addt('southern-africa','great-trek-1836')
addt('royal-propaganda','great-trek-1836')
addt('founding-ancestors','great-trek-1836')
# --- batch 35 part 3 (2026-11-22): empires, world wars and their aftermath 1884-2012
C.update({'berlin-conference-1884':'history','world-war-one':'history catastrophes','angels-of-mons':'myth-legend religion hoaxes anomalies','world-war-two':'history catastrophes',
'holocaust':'history catastrophes','sharpeville-massacre-1960':'history','mau-mau-uprising':'history','rwandan-genocide-1994':'history catastrophes',
'september-11-attacks':'history catastrophes hoaxes','richard-iii-car-park':'archaeology history science-cosmos'})
addt('resistance-to-empire','berlin-conference-1884 mau-mau-uprising sharpeville-massacre-1960')
addt('myths-about-history','berlin-conference-1884 world-war-two richard-iii-car-park')
addt('changed-understanding','berlin-conference-1884 mau-mau-uprising richard-iii-car-park')
addt('collective-experiences','world-war-one angels-of-mons')
addt('plagues-and-epidemics','world-war-one')
addt('rumour-and-disinformation','angels-of-mons september-11-attacks rwandan-genocide-1994')
addt('media-hoaxes','angels-of-mons')
addt('seeing-what-we-expect','angels-of-mons')
addt('sky-beings','angels-of-mons')
addt('nuclear-age','world-war-two')
addt('erased-from-history','holocaust mau-mau-uprising')
addt('secrets-kept-for-decades','mau-mau-uprising')
addt('southern-africa','sharpeville-massacre-1960')
addt('disasters-and-scapegoats','rwandan-genocide-1994 holocaust')
addt('modern-legends','september-11-attacks')
addt('fringe-theories','september-11-attacks')
addt('hidden-tombs','richard-iii-car-park')
addt('stories-proven-true','richard-iii-car-park')
addt('royal-propaganda','richard-iii-car-park')
addt('genetic-migrations','richard-iii-car-park')
# --- batch 35 part 4 (2026-11-22): legends old and new, contactees and modern scientific controversies
C.update({'prince-madoc':'myth-legend history lost-civilisations','wandering-jew':'myth-legend religion','lorelei-rhine':'myth-legend','tarasque':'myth-legend religion',
'simurgh':'myth-legend religion','mbombo-kuba-creation':'myth-legend religion','elizabeth-klarer':'aliens-ufo','im1-interstellar-meteor':'science-cosmos aliens-ufo anomalies',
'north-sentinel-island':'history','tanis-kpg-site':'science-cosmos catastrophes'})
addt('who-got-there-first','prince-madoc')
addt('old-world-inscriptions-in-america','prince-madoc')
addt('outsider-builder-claims','prince-madoc')
addt('ocean-voyagers','prince-madoc')
addt('lost-tribes','prince-madoc')
addt('celtic-worlds','prince-madoc')
addt('royal-propaganda','prince-madoc')
addt('native-north-america','prince-madoc')
addt('elixirs-of-immortality','wandering-jew')
addt('divine-punishment','wandering-jew')
addt('travellers-tales','wandering-jew')
addt('water-spirits','lorelei-rhine tarasque')
addt('modern-legends','lorelei-rhine')
addt('literary-forgeries','lorelei-rhine')
addt('sea-mysteries','lorelei-rhine')
addt('dragon-slayers','tarasque')
addt('serpent-beings','tarasque')
addt('giant-birds','simurgh')
addt('iranian-worlds','simurgh')
addt('creation-myths','mbombo-kuba-creation')
addt('thunder-gods','mbombo-kuba-creation')
addt('sacred-kingship','mbombo-kuba-creation')
addt('contactees','elizabeth-klarer')
addt('close-encounters','elizabeth-klarer')
addt('southern-africa','elizabeth-klarer')
addt('anomalous-photos','elizabeth-klarer')
addt('interstellar-visitors','im1-interstellar-meteor')
addt('life-beyond-earth','im1-interstellar-meteor')
addt('falls-from-the-sky','im1-interstellar-meteor')
addt('voices-of-doubt','im1-interstellar-meteor')
addt('hidden-peoples','north-sentinel-island')
addt('tsunami-memory','north-sentinel-island')
addt('plagues-and-epidemics','north-sentinel-island')
addt('mass-extinctions','tanis-kpg-site')
addt('cosmic-impacts','tanis-kpg-site')
addt('deep-time-earth','tanis-kpg-site')
# --- batch 36 part 1 (2026-11-23): deep time and human origins (extinctions, Cambrian fossils, early hominins, Sahul megafauna, early Americans, an Indian impact crater)
C.update({'late-ordovician-extinction':'science-cosmos catastrophes','burgess-shale':'science-cosmos','archaeopteryx':'science-cosmos hoaxes',
'ardipithecus-ardi':'science-cosmos archaeology','gigantopithecus':'science-cosmos anomalies myth-legend','acheulean-handaxes':'archaeology science-cosmos',
'sahul-megafauna':'science-cosmos catastrophes myth-legend','florisbad-skull':'science-cosmos archaeology','niah-deep-skull':'archaeology science-cosmos',
'bluefish-caves':'archaeology','lonar-crater':'science-cosmos catastrophes myth-legend'})
addt('mass-extinctions','late-ordovician-extinction sahul-megafauna')
addt('deep-time-earth','late-ordovician-extinction burgess-shale archaeopteryx')
addt('abrupt-climate-shocks','late-ordovician-extinction')
addt('how-life-began','burgess-shale')
addt('changed-understanding','burgess-shale archaeopteryx ardipithecus-ardi acheulean-handaxes bluefish-caves niah-deep-skull')
addt('dragons-and-fossils','archaeopteryx gigantopithecus sahul-megafauna')
addt('hoaxes-exposed','archaeopteryx')
addt('voices-of-doubt','archaeopteryx')
addt('human-origins','ardipithecus-ardi acheulean-handaxes florisbad-skull niah-deep-skull')
addt('cryptids','gigantopithecus')
addt('vanished-species','gigantopithecus sahul-megafauna')
addt('rejected-pioneers','acheulean-handaxes bluefish-caves')
addt('dating-the-past','acheulean-handaxes florisbad-skull lonar-crater')
addt('deep-oral-memory','sahul-megafauna')
addt('cradle-of-humankind','florisbad-skull')
addt('southern-africa','florisbad-skull')
addt('island-southeast-asia','niah-deep-skull')
addt('first-americans','bluefish-caves')
addt('genetic-migrations','bluefish-caves')
addt('cosmic-impacts','lonar-crater')
addt('sky-stones','lonar-crater')
addt('south-asian-epics','lonar-crater')
# --- batch 36 part 2 (2026-11-23): South and Southeast Asia (Tamil Nadu, the Ganges plain, Gandhara, Kerala, Rajasthan, Assam, Vietnam, Malay world, Cambodia)
C.update({'keezhadi':'archaeology history','sinauli-carts':'archaeology history myth-legend','taxila':'history archaeology religion','muziris-pattanam':'history archaeology',
'brihadisvara-temple':'history religion anomalies','bhangarh-fort':'myth-legend anomalies','jatinga-birds':'anomalies science-cosmos','lac-long-quan-au-co':'myth-legend history',
'kuntilanak-pontianak':'myth-legend','bujang-valley':'archaeology history','mahendraparvata-lidar':'archaeology history lost-civilisations'})
addt('origins-of-writing','keezhadi')
addt('dating-the-past','keezhadi')
addt('changed-understanding','keezhadi muziris-pattanam mahendraparvata-lidar')
addt('myths-about-history','sinauli-carts brihadisvara-temple lac-long-quan-au-co')
addt('south-asian-epics','sinauli-carts')
addt('bronze-age-world','sinauli-carts')
addt('genetic-migrations','sinauli-carts')
addt('silk-road','taxila')
addt('classical-world','taxila muziris-pattanam')
addt('trade-networks','taxila muziris-pattanam bujang-valley')
addt('travellers-tales','taxila')
addt('lost-libraries','taxila')
addt('sunken-cities','muziris-pattanam')
addt('giant-monuments','brihadisvara-temple')
addt('sacred-kingship','brihadisvara-temple mahendraparvata-lidar lac-long-quan-au-co')
addt('ancient-astronomy','brihadisvara-temple')
addt('seeing-what-we-expect','brihadisvara-temple bhangarh-fort jatinga-birds')
addt('curses-and-hauntings','bhangarh-fort')
addt('haunted-houses','bhangarh-fort')
addt('modern-legends','bhangarh-fort jatinga-birds')
addt('collective-experiences','jatinga-birds')
addt('born-from-eggs','lac-long-quan-au-co')
addt('founding-ancestors','lac-long-quan-au-co kuntilanak-pontianak')
addt('serpent-beings','lac-long-quan-au-co')
addt('southeast-asian-kingdoms','lac-long-quan-au-co bujang-valley mahendraparvata-lidar')
addt('night-demons','kuntilanak-pontianak')
addt('shapeshifters','kuntilanak-pontianak')
addt('island-southeast-asia','kuntilanak-pontianak bujang-valley')
addt('lidar-discoveries','mahendraparvata-lidar')
addt('rediscovered-civilisations','mahendraparvata-lidar bujang-valley')
addt('water-engineering','mahendraparvata-lidar')
# --- batch 36 part 3 (2026-11-23): Oceania and the Americas (Panama land bridge, Spirit Cave, Etowah, Caracol, Teyuna, Canudos, Fordlândia, Batavia, Leluh, drop bear)
C.update({'great-american-interchange':'science-cosmos','spirit-cave-mummy':'archaeology science-cosmos history','etowah-mounds':'archaeology history religion',
'caracol-maya':'archaeology history','ciudad-perdida':'archaeology lost-civilisations history','canudos-war':'history religion','fordlandia':'history',
'batavia-wreck-1629':'history archaeology catastrophes','leluh-kosrae':'archaeology history lost-civilisations','drop-bear':'hoaxes myth-legend'})
addt('deep-time-earth','great-american-interchange')
addt('vanished-species','great-american-interchange')
addt('vanished-landscapes','great-american-interchange')
addt('southern-cone','great-american-interchange')
addt('mummies','spirit-cave-mummy')
addt('repatriation-debates','spirit-cave-mummy')
addt('first-americans','spirit-cave-mummy')
addt('genetic-migrations','spirit-cave-mummy')
addt('native-north-america','spirit-cave-mummy etowah-mounds')
addt('changed-understanding','spirit-cave-mummy caracol-maya')
addt('dating-the-past','spirit-cave-mummy')
addt('outsider-builder-claims','etowah-mounds leluh-kosrae')
addt('giant-monuments','etowah-mounds caracol-maya leluh-kosrae')
addt('sky-beings','etowah-mounds')
addt('central-america','caracol-maya')
addt('lidar-discoveries','caracol-maya')
addt('rediscovered-civilisations','caracol-maya ciudad-perdida')
addt('hidden-kingdoms','ciudad-perdida')
addt('lost-treasures','ciudad-perdida')
addt('millenarian-movements','canudos-war')
addt('returning-saviours','canudos-war')
addt('sleeping-heroes','canudos-war')
addt('resistance-to-empire','canudos-war fordlandia')
addt('prophecies','canudos-war')
addt('knowledge-and-power','fordlandia')
addt('science-gone-wrong','fordlandia')
addt('ocean-voyagers','batavia-wreck-1629')
addt('shipwrecks','batavia-wreck-1629 bounty-pitcairn uluburun-shipwreck mahogany-ship lusitania-1915 titanic-futility nemi-ships antikythera')
addt('who-got-there-first','batavia-wreck-1629')
addt('sacred-kingship','leluh-kosrae')
addt('sunken-cities','leluh-kosrae')
addt('modern-legends','drop-bear')
addt('cryptids','drop-bear')
addt('media-hoaxes','drop-bear')
# --- batch 36 part 4 (2026-11-23): Africa (Koumbi Saleh, Khami, Thimlich Ohinga, Harar hyenas, Bambatha, Maji Maji, Herero and Nama genocide, Mbuya Nehanda)
C.update({'koumbi-saleh':'archaeology history lost-civilisations','khami-ruins':'archaeology history','thimlich-ohinga':'archaeology history',
'harar-hyenas':'myth-legend religion','bambatha-rebellion':'history myth-legend','maji-maji-rebellion':'history religion','herero-nama-genocide':'history',
'mbuya-nehanda':'history religion myth-legend'})
addt('sahel-kingdoms','koumbi-saleh')
addt('trade-networks','koumbi-saleh khami-ruins')
addt('rediscovered-civilisations','koumbi-saleh khami-ruins')
addt('rain-and-drought','koumbi-saleh harar-hyenas maji-maji-rebellion')
addt('serpent-beings','koumbi-saleh maji-maji-rebellion')
addt('southern-africa','khami-ruins bambatha-rebellion herero-nama-genocide mbuya-nehanda')
addt('outsider-builder-claims','khami-ruins')
addt('giant-monuments','khami-ruins thimlich-ohinga')
addt('sacred-kingship','khami-ruins mbuya-nehanda')
addt('walls-against-chaos','thimlich-ohinga')
addt('deep-oral-memory','thimlich-ohinga koumbi-saleh')
addt('horn-of-africa','harar-hyenas')
addt('prophecies','harar-hyenas mbuya-nehanda maji-maji-rebellion')
addt('resistance-to-empire','bambatha-rebellion maji-maji-rebellion herero-nama-genocide mbuya-nehanda')
addt('sleeping-heroes','bambatha-rebellion')
addt('myths-about-history','bambatha-rebellion mbuya-nehanda')
addt('millenarian-movements','maji-maji-rebellion')
addt('altered-states','maji-maji-rebellion mbuya-nehanda')
addt('erased-from-history','herero-nama-genocide')
addt('repatriation-debates','herero-nama-genocide')
addt('changed-understanding','herero-nama-genocide')
addt('visionary-women','mbuya-nehanda')
addt('returning-saviours','mbuya-nehanda')
# --- batch 37 part 1 (2026-11-24): Slavic gods, spirits and sanctuaries (Perun, Veles, Mokosh, rusalki, domovoy, leshy, Kupala, Morana, Zbruch Idol, Arkona, Rethra); new threads last-pagan-sanctuaries, spirits-of-house-and-forest
C.update({'perun-thunder-god':'myth-legend religion','veles-serpent-god':'myth-legend religion','mokosh':'myth-legend religion','rusalka':'myth-legend',
'domovoy':'myth-legend','leshy':'myth-legend','kupala-night':'myth-legend religion','morana-marzanna':'myth-legend religion',
'zbruch-idol':'archaeology religion hoaxes','arkona-svantevit':'history archaeology religion','rethra':'history archaeology religion lost-civilisations'})
addt('slavic-worlds','perun-thunder-god veles-serpent-god mokosh rusalka domovoy leshy kupala-night morana-marzanna zbruch-idol arkona-svantevit rethra')
addt('thunder-gods','perun-thunder-god veles-serpent-god')
addt('serpent-beings','veles-serpent-god')
addt('dragon-slayers','perun-thunder-god')
addt('water-spirits','rusalka kupala-night morana-marzanna')
addt('shapeshifters','leshy')
addt('night-demons','domovoy rusalka')
addt('suppressed-beliefs','perun-thunder-god mokosh kupala-night morana-marzanna arkona-svantevit rethra')
addt('last-pagan-sanctuaries','perun-thunder-god zbruch-idol arkona-svantevit rethra lithuania-last-pagans rus-baptism')
addt('spirits-of-house-and-forest','domovoy leshy curupira tikbalang menehune')
addt('holy-wars','arkona-svantevit rethra')
addt('sacred-kingship','arkona-svantevit')
addt('prophecies','arkona-svantevit rethra')
addt('lost-civilisations','rethra')
addt('erased-from-history','arkona-svantevit rethra')
addt('vanished-landscapes','arkona-svantevit')
addt('forged-documents','zbruch-idol')
addt('changed-understanding','zbruch-idol')
addt('sun-cults','kupala-night')
addt('origin-of-death','morana-marzanna')
addt('world-trees','zbruch-idol')
# --- batch 37 part 2 (2026-11-24): West and East Slavic legends, forgeries, Bohemia and Hungary (Wawel Dragon, Lech/Czech/Rus, Libuše, Biskupin, Book of Veles, Tale of Igor, Prague Orloj, Jan Hus, Onfim and birch-bark letters, Turul)
C.update({'wawel-dragon':'myth-legend science-cosmos','lech-czech-rus':'myth-legend history','libuse-prague':'myth-legend history','biskupin':'archaeology history',
'book-of-veles':'hoaxes religion myth-legend','tale-of-igor':'history hoaxes','prague-orloj':'history science-cosmos myth-legend','jan-hus':'history religion',
'onfim-birch-bark':'archaeology history','turul':'myth-legend history'})
addt('slavic-worlds','wawel-dragon lech-czech-rus libuse-prague biskupin book-of-veles tale-of-igor prague-orloj jan-hus onfim-birch-bark')
addt('dragons-and-fossils','wawel-dragon')
addt('dragon-slayers','wawel-dragon')
addt('founding-ancestors','lech-czech-rus libuse-prague turul wawel-dragon')
addt('ancestral-homelands','lech-czech-rus')
addt('royal-propaganda','lech-czech-rus libuse-prague turul biskupin')
addt('visionary-women','libuse-prague')
addt('prophecies','libuse-prague jan-hus')
addt('sacred-kingship','libuse-prague turul')
addt('myths-about-history','biskupin lech-czech-rus prague-orloj')
addt('knowledge-and-power','biskupin book-of-veles jan-hus onfim-birch-bark')
addt('fringe-theories','book-of-veles')
addt('forged-documents','book-of-veles tale-of-igor')
addt('literary-forgeries','book-of-veles tale-of-igor')
addt('contested-texts','tale-of-igor book-of-veles')
addt('hidden-scriptures','book-of-veles')
addt('lost-evidence','book-of-veles tale-of-igor')
addt('eclipses-in-history','tale-of-igor')
addt('steppe-empires','tale-of-igor turul')
addt('ancient-astronomy','prague-orloj')
addt('automata-and-robots','prague-orloj')
addt('holy-wars','jan-hus')
addt('suppressed-beliefs','jan-hus')
addt('rejected-pioneers','jan-hus')
addt('origins-of-writing','onfim-birch-bark')
addt('ordinary-lives','onfim-birch-bark')
addt('changed-understanding','onfim-birch-bark biskupin prague-orloj')
addt('stories-proven-true','onfim-birch-bark')
addt('giant-birds','turul')
addt('balkan-crossroads','turul')
# --- batch 37 part 3 (2026-11-24): Rus' epics, the Carpathians, vampires and Romanian anomalies (Ilya Muromets, Svyatogor, Sadko, Sarmizegetusa Regia, Zalmoxis, Elizabeth Báthory, Mohács, Petar Blagojević, vampire burials, Bucegi Sphinx, Hoia-Baciu)
C.update({'ilya-muromets':'myth-legend history','svyatogor':'myth-legend','sadko':'myth-legend history','sarmizegetusa-regia':'archaeology history','zalmoxis':'myth-legend religion',
'elizabeth-bathory':'history myth-legend','mohacs-1526':'history','plogojowitz-1725':'history myth-legend anomalies','vampire-burials':'archaeology myth-legend',
'bucegi-sphinx':'anomalies lost-civilisations science-cosmos','hoia-baciu-forest':'anomalies aliens-ufo myth-legend'})
addt('slavic-worlds','ilya-muromets svyatogor sadko plogojowitz-1725 vampire-burials')
addt('balkan-crossroads','sarmizegetusa-regia zalmoxis plogojowitz-1725 vampire-burials bucegi-sphinx hoia-baciu-forest elizabeth-bathory mohacs-1526')
addt('sleeping-heroes','ilya-muromets')
addt('miracle-workers','ilya-muromets')
addt('sacred-relics','ilya-muromets')
addt('thunder-gods','ilya-muromets')
addt('giants-and-little-people','svyatogor ilya-muromets')
addt('petrified-beings','svyatogor')
addt('otherworld-visits','sadko')
addt('water-spirits','sadko')
addt('travellers-tales','sadko')
addt('resistance-to-empire','sarmizegetusa-regia')
addt('lost-treasures','sarmizegetusa-regia')
addt('ancient-astronomy','sarmizegetusa-regia')
addt('classical-world','sarmizegetusa-regia zalmoxis')
addt('descents-to-the-underworld','zalmoxis')
addt('returning-saviours','zalmoxis')
addt('human-sacrifice','zalmoxis')
addt('civilising-teachers','zalmoxis')
addt('myths-about-history','elizabeth-bathory zalmoxis')
addt('rumour-and-disinformation','elizabeth-bathory')
addt('witch-hunts','elizabeth-bathory')
addt('unsolved-crimes','elizabeth-bathory')
addt('elixirs-of-immortality','elizabeth-bathory')
addt('ottoman-and-safavid','mohacs-1526')
addt('holy-wars','mohacs-1526')
addt('divine-punishment','mohacs-1526')
addt('vampire-panics','plogojowitz-1725 vampire-burials elizabeth-bathory')
addt('collective-experiences','plogojowitz-1725')
addt('plagues-and-epidemics','plogojowitz-1725 vampire-burials')
addt('disasters-and-scapegoats','vampire-burials')
addt('pareidolia','bucegi-sphinx')
addt('sacred-rocks-and-mountains','bucegi-sphinx')
addt('fringe-theories','bucegi-sphinx')
addt('underground-worlds','bucegi-sphinx zalmoxis')
addt('ufo-encounters','hoia-baciu-forest')
addt('anomalous-photos','hoia-baciu-forest')
addt('disappearances','hoia-baciu-forest')
addt('curses-and-hauntings','hoia-baciu-forest')
addt('modern-legends','hoia-baciu-forest')
addt('mysterious-lights','hoia-baciu-forest')
# --- batch 37 part 4 (2026-11-24): steppe, Soviet-era secrets, northern legends and modern apparitions (Botai horses, Otrar 1218-20, the Chud, Holodomor, Katyn, Kyshtym 1957, Medjugorje); new thread marian-apparitions
C.update({'botai-horses':'archaeology science-cosmos history','otrar-1219':'history archaeology','chud-legend':'myth-legend history lost-civilisations','holodomor':'history catastrophes',
'katyn-1940':'history','kyshtym-1957':'history catastrophes science-cosmos','medjugorje-1981':'religion anomalies history'})
addt('steppe-empires','botai-horses otrar-1219')
addt('silk-road','otrar-1219')
addt('origins-of-farming','botai-horses')
addt('genetic-migrations','botai-horses')
addt('changed-understanding','botai-horses katyn-1940 kyshtym-1957')
addt('dating-the-past','botai-horses')
addt('mongolia-and-siberia','otrar-1219')
addt('trade-networks','otrar-1219')
addt('slavic-worlds','chud-legend holodomor katyn-1940 kyshtym-1957')
addt('underground-worlds','chud-legend')
addt('hidden-peoples','chud-legend')
addt('arctic-peoples','chud-legend')
addt('lost-treasures','chud-legend')
addt('suppressed-beliefs','chud-legend')
addt('deep-oral-memory','chud-legend')
addt('erased-from-history','holodomor katyn-1940')
addt('rumour-and-disinformation','holodomor katyn-1940')
addt('knowledge-and-power','holodomor katyn-1940 kyshtym-1957')
addt('secrets-kept-for-decades','katyn-1940 kyshtym-1957')
addt('stories-proven-true','katyn-1940 kyshtym-1957')
addt('forged-documents','katyn-1940')
addt('rain-and-drought','holodomor')
addt('cold-war-secrets','kyshtym-1957')
addt('nuclear-age','kyshtym-1957')
addt('science-gone-wrong','kyshtym-1957')
addt('marian-apparitions','medjugorje-1981 lourdes-1858 guadalupe-1531 miracle-of-sun')
addt('children-as-witnesses','medjugorje-1981')
addt('collective-experiences','medjugorje-1981')
addt('balkan-crossroads','medjugorje-1981')
# --- batch 38 part 1: medieval Islamic world and Persia
C.update({'thousand-and-one-nights':'myth-legend history','ibn-sina-canon':'history science-cosmos','al-biruni-earth-radius':'history science-cosmos',
'al-jazari-automata':'history science-cosmos','sack-of-baghdad-1258':'history catastrophes','isra-and-miraj':'religion myth-legend',
'year-of-the-elephant':'history religion myth-legend','al-hakim-disappearance':'history religion anomalies','zahhak-serpent-king':'myth-legend religion',
'tusi-couple-maragheh':'history science-cosmos'})
addt('islamic-golden-age','thousand-and-one-nights ibn-sina-canon al-biruni-earth-radius al-jazari-automata sack-of-baghdad-1258 tusi-couple-maragheh house-of-wisdom al-khwarizmi ibn-al-haytham abbas-ibn-firnas ulugh-beg al-andalus-cordoba ibn-battuta ibn-fadlan')
addt('iranian-worlds','ibn-sina-canon al-biruni-earth-radius zahhak-serpent-king tusi-couple-maragheh')
addt('serpent-beings','zahhak-serpent-king')
addt('dragon-slayers','zahhak-serpent-king')
addt('sleeping-heroes','zahhak-serpent-king')
addt('steppe-empires','sack-of-baghdad-1258 tusi-couple-maragheh')
addt('lost-libraries','sack-of-baghdad-1258')
addt('myths-about-history','sack-of-baghdad-1258 thousand-and-one-nights')
addt('civilisation-collapses','sack-of-baghdad-1258')
addt('automata-and-robots','al-jazari-automata')
addt('ancient-technology','al-jazari-automata')
addt('tested-by-experiment','al-biruni-earth-radius al-jazari-automata')
addt('knowledge-and-power','ibn-sina-canon al-biruni-earth-radius tusi-couple-maragheh')
addt('ancient-astronomy','tusi-couple-maragheh al-biruni-earth-radius')
addt('scientific-revolution','tusi-couple-maragheh')
addt('who-got-there-first','tusi-couple-maragheh')
addt('changed-understanding','tusi-couple-maragheh ibn-sina-canon')
addt('otherworld-visits','isra-and-miraj')
addt('sky-beings','isra-and-miraj')
addt('divine-punishment','year-of-the-elephant')
addt('dating-the-past','year-of-the-elephant')
addt('plagues-and-epidemics','year-of-the-elephant')
addt('disappearances','al-hakim-disappearance')
addt('returning-saviours','al-hakim-disappearance')
addt('sacred-kingship','al-hakim-disappearance zahhak-serpent-king')
addt('travellers-tales','thousand-and-one-nights')
addt('literary-forgeries','thousand-and-one-nights')
addt('resistance-to-empire','zahhak-serpent-king')
# --- batch 38 part 2: Japan and Korea
C.update({'forty-seven-ronin':'history','michizane-tenjin':'myth-legend religion history','abe-no-seimei':'myth-legend history religion',
'okiku-plate-mansion':'myth-legend','shimabara-rebellion':'history religion','ryukyu-kingdom':'history',
'heo-hwang-ok':'myth-legend history','emille-bell':'myth-legend archaeology','mimana-gaya-debate':'history archaeology','tripitaka-koreana':'history religion archaeology'})
addt('japanese-worlds','forty-seven-ronin michizane-tenjin abe-no-seimei okiku-plate-mansion shimabara-rebellion ryukyu-kingdom jomon-pottery izanagi-izanami utsuro-bune mozu-kofun urashima-taro kaguya-hime himiko-yamatai kitsune-tamamo takeuchi-documents namazu hidden-christians-japan kamikaze-typhoons kappa masakado-curse yamato-takeru todaiji-great-buddha amaterasu-cave yamata-no-orochi tale-of-genji tengu meiji-restoration-1868 momotaro dogu-figurines kuchisake-onna sakoku-closed-japan ainu sannai-maruyama heike-crabs')
addt('korean-kingdoms','heo-hwang-ok emille-bell mimana-gaya-debate tripitaka-koreana')
addt('curses-and-hauntings','michizane-tenjin okiku-plate-mansion')
addt('vengeful-spirits','michizane-tenjin okiku-plate-mansion masakado-curse kuchisake-onna')
addt('storm-raisers','michizane-tenjin')
addt('kings-who-became-gods','michizane-tenjin')
addt('shapeshifters','abe-no-seimei')
addt('miracle-workers','abe-no-seimei')
addt('myths-about-history','forty-seven-ronin')
addt('royal-propaganda','forty-seven-ronin ryukyu-kingdom mimana-gaya-debate')
addt('resistance-to-empire','shimabara-rebellion ryukyu-kingdom')
addt('suppressed-beliefs','shimabara-rebellion')
addt('holy-wars','shimabara-rebellion')
addt('millenarian-movements','shimabara-rebellion')
addt('trade-networks','ryukyu-kingdom mimana-gaya-debate')
addt('erased-from-history','ryukyu-kingdom')
addt('ocean-voyagers','heo-hwang-ok')
addt('founding-ancestors','heo-hwang-ok')
addt('genetic-migrations','heo-hwang-ok')
addt('human-sacrifice','emille-bell')
addt('tested-by-experiment','emille-bell')
addt('hoaxes-exposed','emille-bell')
addt('changed-understanding','mimana-gaya-debate emille-bell')
addt('knowledge-and-power','mimana-gaya-debate tripitaka-koreana')
addt('steppe-empires','tripitaka-koreana')
addt('lost-libraries','tripitaka-koreana')
addt('sacred-relics','tripitaka-koreana')
# --- batch 38 part 3: the Arctic, the Caribbean and the Pacific
C.update({'thule-migration':'history archaeology','qilakitsoq-mummies':'archaeology history','labynkyr-devil':'anomalies myth-legend',
'la-navidad-1492':'history archaeology','tula-curacao-1795':'history','nanny-of-the-maroons':'history myth-legend',
'white-witch-rose-hall':'myth-legend hoaxes','laperouse-vanikoro':'history archaeology','blackbeard-1718':'history archaeology myth-legend',
'tui-tonga-maritime-empire':'history archaeology myth-legend'})
addt('arctic-peoples','thule-migration qilakitsoq-mummies')
addt('genetic-migrations','thule-migration')
addt('ocean-voyagers','thule-migration laperouse-vanikoro tui-tonga-maritime-empire')
addt('who-got-there-first','thule-migration la-navidad-1492')
addt('mummies','qilakitsoq-mummies')
addt('ordinary-lives','qilakitsoq-mummies')
addt('cryptids','labynkyr-devil')
addt('mongolia-and-siberia','labynkyr-devil')
addt('water-spirits','labynkyr-devil')
addt('caribbean-worlds','la-navidad-1492 tula-curacao-1795 nanny-of-the-maroons white-witch-rose-hall blackbeard-1718')
addt('shipwrecks','la-navidad-1492 laperouse-vanikoro blackbeard-1718')
addt('disappearances','la-navidad-1492 laperouse-vanikoro')
addt('hoaxes-exposed','la-navidad-1492 white-witch-rose-hall')
addt('slave-revolts-and-maroons','tula-curacao-1795 nanny-of-the-maroons bois-caiman haitian-revolution atlantic-slave-trade')
addt('resistance-to-empire','tula-curacao-1795 nanny-of-the-maroons')
addt('warrior-women','nanny-of-the-maroons')
addt('visionary-women','nanny-of-the-maroons')
addt('miracle-workers','nanny-of-the-maroons')
addt('curses-and-hauntings','white-witch-rose-hall')
addt('haunted-houses','white-witch-rose-hall')
addt('literary-forgeries','white-witch-rose-hall')
addt('myths-about-history','white-witch-rose-hall blackbeard-1718')
addt('sea-mysteries','laperouse-vanikoro')
addt('pacific-wayfinding','tui-tonga-maritime-empire')
addt('sacred-kingship','tui-tonga-maritime-empire')
addt('lost-treasures','blackbeard-1718')
addt('mysterious-lights','blackbeard-1718')
addt('travellers-tales','laperouse-vanikoro')
addt('deep-oral-memory','tui-tonga-maritime-empire thule-migration')
# --- batch 38 part 4: the Andes, 18th-19th century science and 21st-century sky scares
C.update({'chankillo-thirteen-towers':'archaeology science-cosmos','marcahuasi-stone-forest':'anomalies lost-civilisations','vilcabamba-last-inca':'history archaeology',
'lavoisier-oxygen':'science-cosmos history','neptune-discovery-1846':'science-cosmos history','galvani-frankenstein':'science-cosmos history',
'mary-anning-sea-dragons':'science-cosmos history','utah-monolith-2020':'anomalies hoaxes aliens-ufo','chinese-balloon-2023':'history aliens-ufo anomalies',
'drone-sightings-2024':'anomalies aliens-ufo history'})
addt('andean-empires','chankillo-thirteen-towers vilcabamba-last-inca marcahuasi-stone-forest')
addt('ancient-astronomy','chankillo-thirteen-towers')
addt('sun-cults','chankillo-thirteen-towers')
addt('pareidolia','marcahuasi-stone-forest')
addt('seeing-what-we-expect','marcahuasi-stone-forest drone-sightings-2024 chinese-balloon-2023')
addt('outsider-builder-claims','marcahuasi-stone-forest')
addt('fringe-theories','marcahuasi-stone-forest')
addt('lost-civilisations','marcahuasi-stone-forest')
addt('resistance-to-empire','vilcabamba-last-inca')
addt('hidden-kingdoms','vilcabamba-last-inca')
addt('cities-of-gold','vilcabamba-last-inca')
addt('rediscovered-civilisations','vilcabamba-last-inca')
addt('changed-understanding','lavoisier-oxygen neptune-discovery-1846 mary-anning-sea-dragons galvani-frankenstein vilcabamba-last-inca')
addt('scientific-revolution','lavoisier-oxygen neptune-discovery-1846 galvani-frankenstein')
addt('rejected-pioneers','mary-anning-sea-dragons')
addt('who-got-there-first','lavoisier-oxygen neptune-discovery-1846')
addt('phantom-planets','neptune-discovery-1846')
addt('tested-by-experiment','lavoisier-oxygen galvani-frankenstein')
addt('dragons-and-fossils','mary-anning-sea-dragons')
addt('vanished-species','mary-anning-sea-dragons')
addt('deep-time-earth','mary-anning-sea-dragons')
addt('elixirs-of-immortality','galvani-frankenstein')
addt('showmen-and-spectacle','galvani-frankenstein utah-monolith-2020')
addt('internet-folklore','utah-monolith-2020 drone-sightings-2024')
addt('modern-legends','utah-monolith-2020')
addt('collective-experiences','drone-sightings-2024')
addt('ufo-encounters','drone-sightings-2024 chinese-balloon-2023')
addt('official-ufo-investigations','chinese-balloon-2023 drone-sightings-2024')
addt('rumour-and-disinformation','drone-sightings-2024')
addt('radar-cases','chinese-balloon-2023')
addt('phantom-aircraft-scares','chinese-balloon-2023 drone-sightings-2024 mystery-airships ghost-rockets-1946 battle-of-la-1942 foo-fighters')
# --- batch 39 part 1 (2026-11-26): Mesoamerica (Coyolxauhqui Stone, Sun Stone, Moctezuma's headdress, La Malinche, Noche Triste, Dresden Codex, Calakmul, Lady Xoc, Tlaloc, Xochicalco); new thread conquest-of-mexico
C.update({'coyolxauhqui-stone-1978':'archaeology myth-legend history','aztec-sun-stone':'archaeology history myth-legend','moctezuma-headdress':'history archaeology',
'la-malinche':'history','noche-triste-1520':'history archaeology','dresden-codex':'history science-cosmos archaeology','calakmul-snake-kingdom':'archaeology history',
'yaxchilan-lady-xoc':'archaeology history religion','tlaloc-rain-god':'myth-legend religion archaeology','xochicalco':'archaeology history science-cosmos'})
addt('central-america','coyolxauhqui-stone-1978 aztec-sun-stone moctezuma-headdress la-malinche noche-triste-1520 dresden-codex calakmul-snake-kingdom yaxchilan-lady-xoc tlaloc-rain-god xochicalco')
addt('conquest-of-mexico','cortes-quetzalcoatl la-malinche noche-triste-1520 moctezuma-headdress cocoliztli-1545 aztec-sun-stone')
addt('accidental-discoveries','coyolxauhqui-stone-1978 noche-triste-1520')
addt('human-sacrifice','coyolxauhqui-stone-1978 aztec-sun-stone tlaloc-rain-god')
addt('moon-myths','coyolxauhqui-stone-1978')
addt('giant-monuments','coyolxauhqui-stone-1978 aztec-sun-stone')
addt('world-ages-and-resets','aztec-sun-stone dresden-codex')
addt('sun-cults','aztec-sun-stone xochicalco')
addt('suppressed-beliefs','aztec-sun-stone dresden-codex')
addt('changed-understanding','aztec-sun-stone calakmul-snake-kingdom dresden-codex')
addt('repatriation-debates','moctezuma-headdress yaxchilan-lady-xoc')
addt('sacred-kingship','moctezuma-headdress calakmul-snake-kingdom yaxchilan-lady-xoc')
addt('myths-about-history','la-malinche')
addt('lost-treasures','noche-triste-1520 moctezuma-headdress')
addt('stories-proven-true','noche-triste-1520')
addt('ancient-astronomy','dresden-codex xochicalco')
addt('lost-libraries','dresden-codex')
addt('decipherments','dresden-codex calakmul-snake-kingdom')
addt('flood-myths','dresden-codex')
addt('eclipses-in-history','dresden-codex')
addt('doomsday-dates','dresden-codex')
addt('rediscovered-civilisations','calakmul-snake-kingdom xochicalco')
addt('altered-states','yaxchilan-lady-xoc')
addt('visionary-women','yaxchilan-lady-xoc la-malinche')
addt('serpent-beings','yaxchilan-lady-xoc xochicalco')
addt('rain-and-drought','tlaloc-rain-god')
addt('thunder-gods','tlaloc-rain-god')
addt('strange-coincidences','tlaloc-rain-god')
addt('modern-legends','tlaloc-rain-god')
addt('civilisation-collapses','xochicalco calakmul-snake-kingdom')
# --- batch 39 part 2 (2026-11-26): Aboriginal Australia and Polynesia (Baiame, Tiddalik, Kow Swamp, Wilgie Mia, Gympie Pyramid, Marree Man, Knowles 1988, Truganini, the Arioi and 'Oro, Ta'aroa and A'a); new thread aboriginal-australia
C.update({'baiame-sky-father':'myth-legend religion','tiddalik-frog':'myth-legend','kow-swamp-burials':'archaeology science-cosmos','wilgie-mia-ochre-mine':'archaeology history',
'gympie-pyramid':'hoaxes lost-civilisations anomalies','marree-man-1998':'anomalies hoaxes','knowles-nullarbor-1988':'aliens-ufo anomalies','truganini-last-tasmanian-myth':'history',
'arioi-and-oro':'history religion','taaroa-cosmic-egg':'myth-legend religion'})
addt('aboriginal-australia','baiame-sky-father tiddalik-frog kow-swamp-burials wilgie-mia-ochre-mine gympie-pyramid marree-man-1998 truganini-last-tasmanian-myth aboriginal-coast wurdi-youang emu-in-the-sky rainbow-serpent wandjina seven-sisters budj-bim lake-mungo bunyip murujuga-rock-art gwion-gwion madjedbebe sahul-megafauna uluru wolfe-creek min-min')
addt('sky-beings','baiame-sky-father')
addt('creation-myths','baiame-sky-father taaroa-cosmic-egg')
addt('civilising-teachers','baiame-sky-father')
addt('flood-myths','tiddalik-frog')
addt('rain-and-drought','tiddalik-frog')
addt('deep-oral-memory','tiddalik-frog')
addt('human-origins','kow-swamp-burials')
addt('changed-understanding','kow-swamp-burials truganini-last-tasmanian-myth')
addt('repatriation-debates','kow-swamp-burials truganini-last-tasmanian-myth taaroa-cosmic-egg')
addt('dating-the-past','kow-swamp-burials wilgie-mia-ochre-mine')
addt('first-art','wilgie-mia-ochre-mine')
addt('trade-networks','wilgie-mia-ochre-mine')
addt('outsider-builder-claims','gympie-pyramid')
addt('fringe-theories','gympie-pyramid')
addt('who-got-there-first','gympie-pyramid')
addt('hoaxes-exposed','gympie-pyramid')
addt('hill-figures','marree-man-1998')
addt('modern-legends','marree-man-1998 knowles-nullarbor-1988')
addt('ufo-encounters','knowles-nullarbor-1988')
addt('close-encounters','knowles-nullarbor-1988')
addt('seeing-what-we-expect','knowles-nullarbor-1988')
addt('mysterious-lights','knowles-nullarbor-1988')
addt('erased-from-history','truganini-last-tasmanian-myth')
addt('myths-about-history','truganini-last-tasmanian-myth')
addt('resistance-to-empire','truganini-last-tasmanian-myth')
addt('secret-societies','arioi-and-oro')
addt('human-sacrifice','arioi-and-oro')
addt('ocean-voyagers','arioi-and-oro')
addt('pacific-wayfinding','arioi-and-oro tupaia-chart')
addt('born-from-eggs','taaroa-cosmic-egg pangu')
# --- batch 39 part 3 (2026-11-26): China and Central Asia (Zhou conquest and the Mandate of Heaven, burning of the books, Mulan, White Snake and Leifeng Pagoda, Boxer Uprising, Red Cliffs, Fuxi's trigrams and Leibniz, the secret of silk, Sima Qian, Merv 1221); new threads chinese-worlds, bulletproof-magic
C.update({'zhou-conquest-mandate':'history','burning-of-books-213bce':'history','hua-mulan':'myth-legend history','white-snake-leifeng':'myth-legend religion',
'boxer-rebellion':'history religion','red-cliffs-208':'history myth-legend','fuxi-bagua':'myth-legend science-cosmos','silk-secret-smuggled':'history archaeology',
'sima-qian-shiji':'history','merv-1221':'history archaeology catastrophes'})
addt('chinese-worlds','zhou-conquest-mandate burning-of-books-213bce hua-mulan white-snake-leifeng boxer-rebellion red-cliffs-208 fuxi-bagua silk-secret-smuggled sima-qian-shiji nuwa yellow-emperor hou-yi change-moon-goddess xia-dynasty oracle-bones fu-hao sanxingdui xu-fu qin-mausoleum xuanzang-journey sun-wukong zhang-heng-seismoscope cai-lun-paper an-lushan-rebellion taiping-rebellion zheng-he great-wall pangu laozi-daodejing confucius cowherd-weaver-girl hongshan-jade-dragon yu-flood xin-zhui penglai zhang-qian dunhuang-library-cave')
addt('bulletproof-magic','boxer-rebellion maji-maji-rebellion ghost-dance nanny-of-the-maroons')
addt('sacred-kingship','zhou-conquest-mandate')
addt('sky-omens','zhou-conquest-mandate')
addt('royal-propaganda','zhou-conquest-mandate burning-of-books-213bce')
addt('dating-the-past','zhou-conquest-mandate')
addt('ancient-astronomy','zhou-conquest-mandate')
addt('lost-libraries','burning-of-books-213bce')
addt('knowledge-and-power','burning-of-books-213bce sima-qian-shiji')
addt('suppressed-beliefs','burning-of-books-213bce')
addt('elixirs-of-immortality','burning-of-books-213bce white-snake-leifeng')
addt('myths-about-history','burning-of-books-213bce hua-mulan red-cliffs-208 boxer-rebellion')
addt('warrior-women','hua-mulan')
addt('serpent-beings','white-snake-leifeng fuxi-bagua')
addt('shapeshifters','white-snake-leifeng')
addt('millenarian-movements','boxer-rebellion')
addt('resistance-to-empire','boxer-rebellion')
addt('rumour-and-disinformation','boxer-rebellion')
addt('rain-and-drought','boxer-rebellion')
addt('storms-that-changed-history','red-cliffs-208')
addt('civilising-teachers','fuxi-bagua')
addt('flood-myths','fuxi-bagua')
addt('divine-twins','fuxi-bagua')
addt('who-got-there-first','fuxi-bagua')
addt('silk-road','silk-secret-smuggled merv-1221')
addt('trade-networks','silk-secret-smuggled')
addt('byzantine-world','silk-secret-smuggled')
addt('stories-proven-true','sima-qian-shiji')
addt('steppe-empires','merv-1221')
addt('civilisation-collapses','merv-1221')
addt('iranian-worlds','merv-1221')
# --- batch 39 part 4 (2026-11-26): Near East, Norse, cryptids, hoaxes and Cold War secrets (Nabonidus and Ennigaldi's museum, Behemoth and Leviathan, Oseberg ship, Temple at Uppsala, Minnesota Iceman, MKUltra, Stargate remote viewing, Operation Paperclip, Tiara of Saitaphernes, Palomares 1966); new thread norse-worlds
C.update({'nabonidus-first-archaeologist':'history archaeology religion','behemoth-and-leviathan':'myth-legend religion','oseberg-ship':'archaeology history','uppsala-temple':'history religion archaeology',
'minnesota-iceman':'hoaxes anomalies','mkultra':'history','stargate-remote-viewing':'history anomalies science-cosmos','operation-paperclip':'history science-cosmos',
'tiara-of-saitaphernes':'hoaxes archaeology','palomares-1966':'history catastrophes'})
addt('norse-worlds','oseberg-ship uppsala-temple yggdrasil ragnarok loki-bound thor-mjolnir berserkers sigurd-fafnir vinland ulfberht viking-sunstone lewis-chessmen huldufolk rok-runestone wild-hunt')
addt('mesopotamia-and-anatolia','nabonidus-first-archaeologist')
addt('sacred-kingship','nabonidus-first-archaeologist')
addt('moon-myths','nabonidus-first-archaeologist')
addt('bible-and-archaeology','nabonidus-first-archaeologist')
addt('dating-the-past','nabonidus-first-archaeologist')
addt('myths-about-history','nabonidus-first-archaeologist uppsala-temple')
addt('dragons-and-fossils','behemoth-and-leviathan')
addt('serpent-beings','behemoth-and-leviathan')
addt('dragon-slayers','behemoth-and-leviathan')
addt('levant-crossroads','behemoth-and-leviathan')
addt('human-sacrifice','oseberg-ship uppsala-temple')
addt('genetic-migrations','oseberg-ship')
addt('last-pagan-sanctuaries','uppsala-temple')
addt('world-trees','uppsala-temple')
addt('cryptids','minnesota-iceman')
addt('hoaxes-exposed','minnesota-iceman tiara-of-saitaphernes')
addt('showmen-and-spectacle','minnesota-iceman')
addt('cold-war-secrets','mkultra stargate-remote-viewing operation-paperclip palomares-1966')
addt('secrets-kept-for-decades','mkultra stargate-remote-viewing operation-paperclip palomares-1966')
addt('science-gone-wrong','mkultra')
addt('altered-states','mkultra stargate-remote-viewing')
addt('knowledge-and-power','mkultra')
addt('stories-proven-true','mkultra')
addt('scientists-and-the-occult','stargate-remote-viewing')
addt('tested-by-experiment','stargate-remote-viewing')
addt('space-race','operation-paperclip')
addt('steppe-empires','tiara-of-saitaphernes')
addt('seeing-what-we-expect','tiara-of-saitaphernes minnesota-iceman')
addt('nuclear-age','palomares-1966')
addt('near-misses','palomares-1966')
# --- batch 40 part 1 (2026-11-27): deep prehistory (Venus of Dolni Vestonice, Venus of Willendorf, Skhul and Qafzeh, Misliya jaw, Apidima 1, Cerutti Mastodon, Cosquer Cave, Teshik-Tash, Anzick-1); new threads out-of-africa-waves, venus-figurines, neanderthal-minds
C.update({'venus-dolni-vestonice':'archaeology','venus-of-willendorf':'archaeology','skhul-qafzeh':'archaeology science-cosmos','misliya-jawbone':'archaeology science-cosmos',
'apidima-skull':'archaeology science-cosmos','cerutti-mastodon':'archaeology anomalies','cosquer-cave':'archaeology catastrophes','teshik-tash':'archaeology science-cosmos','anzick-child':'archaeology history science-cosmos'})
addt('out-of-africa-waves','homo-sapiens florisbad-skull skhul-qafzeh misliya-jawbone apidima-skull neanderthal-dna')
addt('venus-figurines','hohle-fels-venus venus-dolni-vestonice venus-of-willendorf')
addt('neanderthal-minds','shanidar-flower-burial teshik-tash skhul-qafzeh neanderthal-dna')
addt('first-art','venus-dolni-vestonice venus-of-willendorf cosquer-cave')
addt('human-origins','skhul-qafzeh misliya-jawbone apidima-skull teshik-tash')
addt('changed-understanding','misliya-jawbone apidima-skull anzick-child cerutti-mastodon')
addt('dating-the-past','misliya-jawbone apidima-skull cerutti-mastodon')
addt('first-americans','cerutti-mastodon anzick-child')
addt('who-got-there-first','cerutti-mastodon anzick-child')
addt('genetic-migrations','anzick-child teshik-tash')
addt('repatriation-debates','anzick-child')
addt('ice-age-burials','anzick-child skhul-qafzeh teshik-tash')
addt('vanished-landscapes','cosquer-cave')
addt('trade-networks','venus-of-willendorf')
addt('fringe-theories','cerutti-mastodon')
# --- batch 40 part 2 (2026-11-27): Copper/Bronze Age Europe and Anatolia, disputed early writing (Arslantepe, El Argar, Los Millares, Hochdorf, Mold gold cape, Hand of Irulegi, Must Farm, Cascajal Block, Dispilio tablet); new thread first-states
C.update({'arslantepe-swords':'archaeology history','el-argar':'archaeology history','los-millares':'archaeology history','hochdorf-chieftain':'archaeology history',
'mold-gold-cape':'archaeology myth-legend anomalies','hand-of-irulegi':'archaeology history','must-farm':'archaeology catastrophes history','cascajal-block':'archaeology anomalies','dispilio-tablet':'archaeology anomalies'})
addt('first-states','arslantepe-swords el-argar los-millares uruk')
addt('bronze-age-world','arslantepe-swords el-argar mold-gold-cape must-farm tollense-battlefield')
addt('origins-of-writing','hand-of-irulegi cascajal-block dispilio-tablet')
addt('decipherments','hand-of-irulegi cascajal-block')
addt('megalithic-europe','los-millares')
addt('hidden-tombs','hochdorf-chieftain mold-gold-cape')
addt('celtic-worlds','hochdorf-chieftain')
addt('curses-and-hauntings','mold-gold-cape')
addt('deep-oral-memory','mold-gold-cape')
addt('visionary-women','el-argar')
addt('warrior-women','el-argar')
addt('ordinary-lives','must-farm')
addt('changed-understanding','los-millares must-farm')
addt('mesopotamia-and-anatolia','arslantepe-swords')
addt('human-sacrifice','arslantepe-swords')
addt('central-america','cascajal-block')
addt('hoaxes-exposed','cascajal-block')
addt('balkan-crossroads','dispilio-tablet')
addt('contested-texts','dispilio-tablet cascajal-block hand-of-irulegi')
addt('trade-networks','hochdorf-chieftain')
addt('civilisation-collapses','el-argar')
# --- batch 40 part 3 (2026-11-27): world myths and folk beings (Obatala, Taino zemis and Guabancex, tupilaq, sisiutl, Dzunukwa, Korpokkur, Saule, Basajaun, Pombero); new threads clay-made-humans, wild-people-of-the-woods, culture-theft
C.update({'obatala-palm-wine':'myth-legend religion','taino-zemis-guabancex':'myth-legend religion catastrophes','tupilaq':'myth-legend','sisiutl':'myth-legend',
'dzunukwa':'myth-legend','korpokkur':'myth-legend lost-civilisations','saule-baltic-sun':'myth-legend religion','basajaun':'myth-legend','pombero':'myth-legend'})
addt('yoruba-worlds','obatala-palm-wine oduduwa yoruba-orisha')
addt('creation-myths','obatala-palm-wine')
addt('clay-made-humans','obatala-palm-wine nuwa prometheus golem-of-prague tupilaq')
addt('trickster-tales','obatala-palm-wine basajaun')
addt('caribbean-worlds','taino-zemis-guabancex taino-survival')
addt('storm-raisers','taino-zemis-guabancex')
addt('storms-that-changed-history','taino-zemis-guabancex')
addt('altered-states','taino-zemis-guabancex')
addt('arctic-peoples','tupilaq')
addt('pacific-northwest','sisiutl dzunukwa potlatch-ban')
addt('serpent-beings','sisiutl')
addt('cryptids','sisiutl dzunukwa basajaun')
addt('wild-people-of-the-woods','dzunukwa basajaun bigfoot-film yeti pombero')
addt('giants-and-little-people','dzunukwa korpokkur pombero menehune ebu-gogo')
addt('hidden-peoples','korpokkur')
addt('japanese-worlds','korpokkur ainu')
addt('myths-about-history','korpokkur')
addt('moon-myths','saule-baltic-sun')
addt('sun-cults','saule-baltic-sun')
addt('last-pagan-sanctuaries','saule-baltic-sun lithuania-last-pagans')
addt('thunder-gods','saule-baltic-sun perun-thunder-god')
addt('culture-theft','basajaun prometheus maui')
addt('fire-thieves','basajaun')
addt('spirits-of-house-and-forest','pombero basajaun')
addt('southern-cone','pombero')
# --- batch 40 part 4 (2026-11-27): Cold War UFO cases, modern mysteries, relics and out-of-place objects (Maury Island 1947, Kinross 1953, Dechmont Woods 1979, Toynbee tiles, Shugborough inscription, Lycurgus Cup, Zeno map, Holy Lance, Tecaxic-Calixtlahuaca head, Eltanin antenna)
C.update({'maury-island-1947':'aliens-ufo hoaxes history','kinross-moncla-1953':'aliens-ufo anomalies history','dechmont-woods-1979':'aliens-ufo anomalies','toynbee-tiles':'anomalies history',
'shugborough-inscription':'anomalies history','lycurgus-cup':'archaeology science-cosmos anomalies','zeno-map':'history hoaxes anomalies','holy-lance':'religion history myth-legend',
'tecaxic-head':'archaeology anomalies','eltanin-antenna':'aliens-ufo hoaxes anomalies science-cosmos'})
addt('ufo-encounters','maury-island-1947 kinross-moncla-1953 dechmont-woods-1979')
addt('hoaxes-exposed','maury-island-1947 eltanin-antenna zeno-map')
addt('modern-legends','maury-island-1947 toynbee-tiles men-in-black')
addt('official-ufo-investigations','maury-island-1947 kinross-moncla-1953 project-blue-book')
addt('cold-war-secrets','kinross-moncla-1953')
addt('radar-cases','kinross-moncla-1953')
addt('disappearances','kinross-moncla-1953')
addt('close-encounters','dechmont-woods-1979')
addt('alien-abductions','dechmont-woods-1979')
addt('seeing-what-we-expect','dechmont-woods-1979 eltanin-antenna')
addt('ciphers-and-codes','toynbee-tiles shugborough-inscription')
addt('internet-folklore','toynbee-tiles')
addt('secret-societies','shugborough-inscription knights-templar holy-grail')
addt('sacred-vessels','holy-grail lycurgus-cup')
addt('ancient-technology','lycurgus-cup')
addt('accidental-discoveries','lycurgus-cup')
addt('classical-world','lycurgus-cup tecaxic-head')
addt('map-mysteries','zeno-map')
addt('phantom-islands','zeno-map')
addt('forged-documents','zeno-map')
addt('who-got-there-first','zeno-map tecaxic-head')
addt('travellers-tales','zeno-map')
addt('sacred-relics','holy-lance')
addt('holy-wars','holy-lance')
addt('royal-propaganda','holy-lance')
addt('myths-about-history','holy-lance')
addt('out-of-place-artifacts','tecaxic-head eltanin-antenna lycurgus-cup')
addt('old-world-inscriptions-in-america','tecaxic-head')
addt('sea-mysteries','eltanin-antenna')
addt('pareidolia','eltanin-antenna')

# --- batch 41 part 1 (2026-11-28): Neanderthal minds, the pre-Clovis debate, first villages and early copper (Bruniquel, Krapina talons, Gorham's engraving, Arene Candide prince, Gilgal figs, Hallan Çemi, Nahal Mishmar, Goseck, Topper, Paisley Caves, Iho Eleru)
C.update({'bruniquel-cave':'archaeology science-cosmos anomalies','krapina-eagle-talons':'archaeology science-cosmos','gorham-cave-engraving':'archaeology science-cosmos anomalies',
'arene-candide-prince':'archaeology history','gilgal-figs':'archaeology science-cosmos history','hallan-cemi':'archaeology history','nahal-mishmar-hoard':'archaeology history religion',
'goseck-circle':'archaeology science-cosmos history','topper-site':'archaeology science-cosmos anomalies','paisley-caves':'archaeology science-cosmos history','iho-eleru-skull':'archaeology science-cosmos anomalies'})
addt('neanderthal-minds','bruniquel-cave krapina-eagle-talons gorham-cave-engraving')
addt('changed-understanding','bruniquel-cave krapina-eagle-talons topper-site paisley-caves iho-eleru-skull gilgal-figs')
addt('human-origins','bruniquel-cave krapina-eagle-talons gorham-cave-engraving iho-eleru-skull')
addt('underground-worlds','bruniquel-cave')
addt('first-art','gorham-cave-engraving krapina-eagle-talons')
addt('ice-age-burials','arene-candide-prince')
addt('trade-networks','arene-candide-prince hallan-cemi nahal-mishmar-hoard')
addt('origins-of-farming','gilgal-figs hallan-cemi')
addt('levant-crossroads','gilgal-figs nahal-mishmar-hoard')
addt('mesopotamia-and-anatolia','hallan-cemi')
addt('hunter-gatherer-monuments','hallan-cemi bruniquel-cave')
addt('lost-treasures','nahal-mishmar-hoard')
addt('ancient-technology','nahal-mishmar-hoard')
addt('ancient-astronomy','goseck-circle')
addt('stone-circles','goseck-circle')
addt('first-americans','topper-site paisley-caves')
addt('dating-the-past','topper-site paisley-caves iho-eleru-skull bruniquel-cave')
addt('genetic-migrations','paisley-caves')
addt('ghost-lineages','iho-eleru-skull denisova-cave homo-naledi homo-floresiensis')
addt('voices-of-doubt','topper-site')
# --- batch 41 part 2 (2026-11-28): world myths (Humbaba, Adapa, Gonggong, Vahagn, Erlik, Klagenfurt lindworm, Bochica, Mamlambo, patupaiarehe, Mishipeshu, Kalevipoeg, Typhon, strigoi); new threads earth-diver-myths, myths-that-travelled
C.update({'humbaba':'myth-legend religion archaeology','adapa':'myth-legend religion','gonggong':'myth-legend catastrophes','vahagn':'myth-legend religion',
'erlik':'myth-legend religion','lindworm-klagenfurt':'myth-legend science-cosmos history','bochica':'myth-legend religion catastrophes','mamlambo':'myth-legend anomalies',
'patupaiarehe':'myth-legend lost-civilisations','mishipeshu':'myth-legend religion','kalevipoeg':'myth-legend history','typhon':'myth-legend catastrophes','strigoi':'myth-legend history religion'})
addt('mesopotamia-and-anatolia','humbaba adapa typhon')
addt('stories-proven-true','humbaba')
addt('giants-and-little-people','humbaba kalevipoeg patupaiarehe typhon')
addt('lost-libraries','humbaba')
addt('elixirs-of-immortality','adapa')
addt('origin-of-death','adapa erlik')
addt('civilising-teachers','adapa bochica patupaiarehe apkallu-oannes')
addt('sky-beings','adapa')
addt('bible-and-archaeology','adapa')
addt('flood-myths','gonggong bochica')
addt('chinese-worlds','gonggong')
addt('creation-myths','gonggong erlik')
addt('serpent-beings','gonggong typhon mamlambo mishipeshu lindworm-klagenfurt')
addt('world-ages-and-resets','gonggong')
addt('dragon-slayers','vahagn lindworm-klagenfurt typhon')
addt('thunder-gods','vahagn typhon')
addt('caucasus-crossroads','vahagn')
addt('last-pagan-sanctuaries','vahagn')
addt('suppressed-beliefs','vahagn')
addt('descents-to-the-underworld','erlik kalevipoeg')
addt('underground-worlds','erlik')
addt('mongolia-and-siberia','erlik tengri')
addt('earth-diver-myths','erlik sky-woman nanabozho')
addt('dragons-and-fossils','lindworm-klagenfurt erlik')
addt('vanished-species','erlik lindworm-klagenfurt')
addt('earthquake-lore','bochica typhon')
addt('returning-saviours','bochica')
addt('sleeping-heroes','kalevipoeg')
addt('outsider-builder-claims','bochica patupaiarehe')
addt('water-spirits','mamlambo mishipeshu')
addt('southern-africa','mamlambo')
addt('cryptids','mamlambo mishipeshu')
addt('monster-panics','mamlambo strigoi')
addt('hidden-peoples','patupaiarehe')
addt('myths-about-history','patupaiarehe kalevipoeg')
addt('native-north-america','mishipeshu')
addt('volcanoes-and-memory','typhon')
addt('myths-that-travelled','typhon humbaba ugarit-baal medusa vahagn')
addt('vampire-panics','strigoi')
addt('literary-forgeries','kalevipoeg')
addt('classical-world','typhon')
addt('balkan-crossroads','strigoi')
addt('modern-legends','strigoi mamlambo')
# --- batch 41 part 3 (2026-11-28): UFO cases, spook lights, booms and collective panics (Mariana film 1950, Cussac 1967, Emilcin 1978, Manises 1979, GIMBAL/GOFAST 2015, Lake Michigan Triangle, Paulding Light, Isdal Woman, Seattle windshield pitting, Monkey-man of Delhi, Halifax Slasher, skyquakes); new thread phantom-attackers
C.update({'mariana-film-1950':'aliens-ufo anomalies history','cussac-1967':'aliens-ufo anomalies','emilcin-1978':'aliens-ufo anomalies','manises-1979':'aliens-ufo anomalies history',
'roosevelt-gimbal-gofast':'aliens-ufo anomalies history','lake-michigan-triangle':'anomalies history catastrophes','paulding-light':'anomalies hoaxes','isdal-woman':'history anomalies',
'seattle-windshield-pitting':'anomalies history hoaxes','monkey-man-delhi':'anomalies history myth-legend','halifax-slasher-1938':'history hoaxes anomalies','skyquakes-barisal-guns':'anomalies science-cosmos'})
addt('ufo-encounters','mariana-film-1950 cussac-1967 emilcin-1978 manises-1979 roosevelt-gimbal-gofast')
addt('official-ufo-investigations','mariana-film-1950 cussac-1967 manises-1979 roosevelt-gimbal-gofast')
addt('anomalous-photos','mariana-film-1950 roosevelt-gimbal-gofast')
addt('close-encounters','cussac-1967 emilcin-1978')
addt('children-as-witnesses','cussac-1967')
addt('alien-abductions','emilcin-1978 vilas-boas-1957')
addt('radar-cases','manises-1979 roosevelt-gimbal-gofast')
addt('secrets-kept-for-decades','manises-1979 cussac-1967 roosevelt-gimbal-gofast')
addt('cold-war-secrets','isdal-woman mariana-film-1950')
addt('seeing-what-we-expect','roosevelt-gimbal-gofast paulding-light seattle-windshield-pitting monkey-man-delhi mariana-film-1950')
addt('disappearances','lake-michigan-triangle')
addt('sea-mysteries','lake-michigan-triangle')
addt('shipwrecks','lake-michigan-triangle')
addt('modern-legends','lake-michigan-triangle paulding-light monkey-man-delhi')
addt('mysterious-lights','paulding-light manises-1979 marfa-lights')
addt('tested-by-experiment','paulding-light')
addt('unsolved-crimes','isdal-woman')
addt('collective-experiences','seattle-windshield-pitting monkey-man-delhi halifax-slasher-1938')
addt('nuclear-age','seattle-windshield-pitting')
addt('monster-panics','monkey-man-delhi')
addt('phantom-attackers','monkey-man-delhi halifax-slasher-1938 spring-heeled-jack mad-gasser-mattoon')
addt('rumour-and-disinformation','halifax-slasher-1938 monkey-man-delhi seattle-windshield-pitting')
addt('disasters-and-scapegoats','halifax-slasher-1938')
addt('hoaxes-exposed','halifax-slasher-1938')
addt('strange-sounds','skyquakes-barisal-guns the-hum')
addt('fortean-phenomena','skyquakes-barisal-guns')
addt('travellers-tales','skyquakes-barisal-guns')
# --- batch 42 part 1 (2026-11-29): Ice Age encounters, burials and skull cups, the green Sahara (Grotte Mandrin, Oase 1, Lapedo child, Red Lady of Paviland, Leang Karampuang, Mezhyrich, Hilazon Tachtit, Gough's Cave, Cheddar Man, Bouldnor Cliff, Gobero, Lothagam North); new threads neanderthal-encounters, when-the-sahara-was-green, cannibalism-real-and-imagined
C.update({'mandrin-cave':'archaeology science-cosmos','oase-1':'archaeology science-cosmos','lapedo-child':'archaeology science-cosmos','red-lady-paviland':'archaeology history religion',
'leang-karampuang':'archaeology history','mezhyrich':'archaeology','hilazon-tachtit':'archaeology religion','gough-cave-skull-cups':'archaeology religion',
'cheddar-man':'archaeology science-cosmos history','bouldnor-cliff':'archaeology lost-civilisations','gobero':'archaeology catastrophes','lothagam-north':'archaeology'})
addt('neanderthal-encounters','mandrin-cave oase-1 lapedo-child neanderthal-dna')
addt('neanderthal-minds','mandrin-cave')
addt('out-of-africa-waves','mandrin-cave oase-1 leang-karampuang')
addt('ghost-lineages','oase-1 mandrin-cave')
addt('genetic-migrations','oase-1 cheddar-man bouldnor-cliff')
addt('human-origins','oase-1 lapedo-child')
addt('changed-understanding','mandrin-cave oase-1 red-lady-paviland leang-karampuang bouldnor-cliff lothagam-north')
addt('ice-age-burials','lapedo-child red-lady-paviland hilazon-tachtit gough-cave-skull-cups cheddar-man')
addt('seeing-what-we-expect','red-lady-paviland cheddar-man')
addt('flood-myths','red-lady-paviland')
addt('first-art','leang-karampuang mezhyrich gough-cave-skull-cups')
addt('dating-the-past','leang-karampuang mandrin-cave red-lady-paviland bouldnor-cliff')
addt('shapeshifters','leang-karampuang')
addt('altered-states','hilazon-tachtit')
addt('visionary-women','hilazon-tachtit')
addt('origins-of-farming','hilazon-tachtit bouldnor-cliff')
addt('cannibalism-real-and-imagined','gough-cave-skull-cups wendigo kalinago-caribs')
addt('myths-about-history','cheddar-man')
addt('vanished-landscapes','bouldnor-cliff gobero lothagam-north mezhyrich')
addt('trade-networks','bouldnor-cliff mezhyrich')
addt('voices-of-doubt','bouldnor-cliff lapedo-child mandrin-cave')
addt('when-the-sahara-was-green','gobero lothagam-north green-sahara cave-of-swimmers tassili-round-heads nabta-playa')
addt('abrupt-climate-shocks','gobero lothagam-north')
addt('giant-monuments','lothagam-north')
addt('hunter-gatherer-monuments','lothagam-north mezhyrich')
# --- batch 42 part 2 (2026-11-29): early medieval Europe and Asia (Staffordshire Hoard, Birka Bj 581, Paektu 946, Jelling stones, Magonia, Cadaver Synod, Ragnar Lodbrok, Donar's Oak, Irminsul, papar, Olga of Kiev, Krum's skull cup); new threads ships-in-the-sky, christianising-the-north, papal-dramas
C.update({'staffordshire-hoard':'archaeology history','birka-bj581':'archaeology history','paektu-millennium-eruption':'catastrophes science-cosmos history','jelling-stones':'history religion archaeology',
'magonia-agobard':'myth-legend aliens-ufo religion history','cadaver-synod':'history religion','ragnar-lodbrok':'myth-legend history','donar-oak':'history religion myth-legend',
'irminsul':'history religion myth-legend hoaxes','papar-iceland':'history archaeology religion','olga-of-kiev':'history myth-legend religion','krum-skull-cup':'history'})
addt('lost-treasures','staffordshire-hoard')
addt('accidental-discoveries','staffordshire-hoard')
addt('holy-wars','staffordshire-hoard irminsul')
addt('warrior-women','birka-bj581 olga-of-kiev')
addt('norse-worlds','birka-bj581 jelling-stones ragnar-lodbrok papar-iceland')
addt('changed-understanding','birka-bj581 paektu-millennium-eruption')
addt('seeing-what-we-expect','birka-bj581')
addt('voices-of-doubt','birka-bj581 papar-iceland')
addt('volcanoes-and-memory','paektu-millennium-eruption')
addt('sky-omens','paektu-millennium-eruption')
addt('dating-the-past','paektu-millennium-eruption miyake-774')
addt('korean-kingdoms','paektu-millennium-eruption')
addt('japanese-worlds','paektu-millennium-eruption')
addt('sacred-rocks-and-mountains','paektu-millennium-eruption')
addt('christianising-the-north','jelling-stones donar-oak irminsul olga-of-kiev papar-iceland thor-mjolnir')
addt('royal-propaganda','jelling-stones krum-skull-cup')
addt('sacred-kingship','jelling-stones')
addt('storm-raisers','magonia-agobard')
addt('sky-beings','magonia-agobard')
addt('ships-in-the-sky','magonia-agobard mystery-airships aurora-texas-1897')
addt('disasters-and-scapegoats','magonia-agobard')
addt('suppressed-beliefs','magonia-agobard donar-oak irminsul')
addt('papal-dramas','cadaver-synod donation-of-constantine pope-joan')
addt('knowledge-and-power','cadaver-synod')
addt('myths-about-history','ragnar-lodbrok irminsul olga-of-kiev')
addt('dragon-slayers','ragnar-lodbrok')
addt('serpent-beings','ragnar-lodbrok')
addt('founding-ancestors','ragnar-lodbrok')
addt('world-trees','donar-oak irminsul')
addt('thunder-gods','donar-oak')
addt('last-pagan-sanctuaries','donar-oak irminsul')
addt('fringe-theories','irminsul')
addt('who-got-there-first','papar-iceland')
addt('ocean-voyagers','papar-iceland')
addt('celtic-worlds','papar-iceland')
addt('slavic-worlds','olga-of-kiev')
addt('myths-that-travelled','olga-of-kiev')
addt('byzantine-world','olga-of-kiev krum-skull-cup')
addt('balkan-crossroads','krum-skull-cup')
addt('steppe-empires','krum-skull-cup')
# --- batch 42 part 3 (2026-11-29): world folk beings and monsters (unicorn, Blemmyes, Shahmaran, dybbuk, kelpie, Krampus, Zmei Gorynych, Sasabonsam, vetala, nagual); new threads monsters-at-the-edge-of-the-map, serpent-women, spirit-possession, cautionary-bogeymen
C.update({'unicorn':'myth-legend hoaxes science-cosmos','blemmyes-headless-men':'history myth-legend','shahmaran':'myth-legend',
'dybbuk':'myth-legend religion','kelpie':'myth-legend','krampus':'myth-legend religion','zmei-gorynych':'myth-legend',
'sasabonsam':'myth-legend','vetala':'myth-legend religion'})
addt('monsters-at-the-edge-of-the-map','unicorn blemmyes-headless-men mandeville-travels')
addt('travellers-tales','unicorn blemmyes-headless-men')
addt('hoaxes-exposed','unicorn')
addt('dragons-and-fossils','unicorn')
addt('gulf-and-indus-trade','unicorn')
addt('myths-about-history','blemmyes-headless-men krampus')
addt('erased-from-history','blemmyes-headless-men')
addt('horn-of-africa','blemmyes-headless-men')
addt('serpent-women','shahmaran melusine white-snake-leifeng mami-wata')
addt('serpent-beings','shahmaran zmei-gorynych')
addt('underground-worlds','shahmaran')
addt('elixirs-of-immortality','shahmaran')
addt('mesopotamia-and-anatolia','shahmaran')
addt('iranian-worlds','shahmaran')
addt('myths-that-travelled','shahmaran sasabonsam')
addt('spirits-of-house-and-forest','sasabonsam')
addt('slavic-worlds','zmei-gorynych')
addt('spirit-possession','dybbuk vetala jiangshi')
addt('altered-states','dybbuk')
addt('night-demons','vetala sasabonsam')
addt('water-spirits','kelpie')
addt('shapeshifters','kelpie zmei-gorynych')
addt('celtic-worlds','kelpie')
addt('cryptids','kelpie')
addt('cautionary-bogeymen','kelpie krampus sasabonsam qalupalik la-llorona baba-yaga')
addt('suppressed-beliefs','krampus')
addt('dragon-slayers','zmei-gorynych')
addt('steppe-empires','zmei-gorynych')
addt('south-asian-epics','vetala')
addt('trickster-tales','vetala')
C.update({'nagual':'myth-legend religion hoaxes'})
addt('shapeshifters','nagual')
addt('central-america','nagual')
addt('suppressed-beliefs','nagual')
addt('altered-states','nagual')
addt('hoaxes-exposed','nagual')
addt('literary-forgeries','nagual')
# --- batch 42 part 4 (2026-11-29): Chiles-Whitted 1948, Van Tassel's Integratron, Loveland frog, British big cats, Tucson lead crosses, dybbuk box; new thread mistaken-animals
C.update({'chiles-whitted-1948':'aliens-ufo anomalies history','van-tassel-integratron':'aliens-ufo religion history','loveland-frog':'anomalies hoaxes myth-legend','british-big-cats':'anomalies myth-legend science-cosmos',
'tucson-artifacts':'hoaxes archaeology lost-civilisations','dybbuk-box':'hoaxes anomalies myth-legend'})
addt('ufo-encounters','chiles-whitted-1948')
addt('official-ufo-investigations','chiles-whitted-1948')
addt('seeing-what-we-expect','chiles-whitted-1948 british-big-cats loveland-frog')
addt('secrets-kept-for-decades','chiles-whitted-1948')
addt('falls-from-the-sky','chiles-whitted-1948')
addt('contactees','van-tassel-integratron adamski-contactee')
addt('sky-beings','van-tassel-integratron')
addt('elixirs-of-immortality','van-tassel-integratron')
addt('nuclear-age','van-tassel-integratron')
addt('sacred-rocks-and-mountains','van-tassel-integratron')
addt('cryptids','loveland-frog british-big-cats')
addt('modern-legends','loveland-frog british-big-cats dybbuk-box')
addt('mistaken-animals','loveland-frog british-big-cats beast-of-gevaudan flatwoods-monster mothman')
addt('collective-experiences','british-big-cats')
addt('rumour-and-disinformation','british-big-cats')
addt('hoaxes-exposed','tucson-artifacts dybbuk-box loveland-frog')
addt('old-world-inscriptions-in-america','tucson-artifacts kensington-runestone bat-creek-stone los-lunas-stone michigan-relics')
addt('who-got-there-first','tucson-artifacts')
addt('forged-documents','tucson-artifacts')
addt('out-of-place-artifacts','tucson-artifacts')
addt('dragons-and-fossils','tucson-artifacts ica-stones acambaro-figures')
addt('curses-and-hauntings','dybbuk-box dybbuk')
addt('internet-folklore','dybbuk-box')
addt('spirit-possession','dybbuk-box')
addt('showmen-and-spectacle','dybbuk-box van-tassel-integratron')
# --- batch 43 part 1 (2026-11-30): the Americas before 1500
C.update({'crow-creek-massacre':'archaeology history','moundville':'archaeology history','maine-penny':'archaeology history anomalies',
'white-buffalo-calf-woman':'myth-legend religion','naylamp-sican':'myth-legend archaeology history','pachacamac':'archaeology history religion',
'san-agustin-statues':'archaeology religion','huaca-prieta':'archaeology science-cosmos','cowboy-wash':'archaeology history','new-fire-ceremony':'history religion science-cosmos'})
addt('native-north-america','crow-creek-massacre moundville white-buffalo-calf-woman cowboy-wash')
addt('prehistoric-violence','crow-creek-massacre cowboy-wash')
addt('rain-and-drought','crow-creek-massacre cowboy-wash naylamp-sican')
addt('repatriation-debates','crow-creek-massacre moundville san-agustin-statues')
addt('giant-monuments','moundville san-agustin-statues')
addt('sacred-kingship','moundville naylamp-sican')
addt('outsider-builder-claims','moundville')
addt('who-got-there-first','maine-penny')
addt('norse-worlds','maine-penny')
addt('out-of-place-artifacts','maine-penny')
addt('trade-networks','maine-penny pachacamac')
addt('prophecies','white-buffalo-calf-woman')
addt('civilising-teachers','white-buffalo-calf-woman naylamp-sican')
addt('returning-saviours','white-buffalo-calf-woman')
addt('andean-empires','naylamp-sican pachacamac huaca-prieta')
addt('founding-ancestors','naylamp-sican')
addt('divine-punishment','naylamp-sican')
addt('ocean-voyagers','naylamp-sican')
addt('lost-treasures','pachacamac')
addt('hidden-tombs','san-agustin-statues')
addt('first-americans','huaca-prieta')
addt('origins-of-farming','huaca-prieta')
addt('changed-understanding','huaca-prieta')
addt('cannibalism-real-and-imagined','cowboy-wash')
addt('civilisation-collapses','cowboy-wash naylamp-sican')
addt('central-america','new-fire-ceremony')
addt('world-ages-and-resets','new-fire-ceremony')
addt('human-sacrifice','new-fire-ceremony')
addt('ancient-astronomy','new-fire-ceremony')
addt('doomsday-dates','new-fire-ceremony')
addt('star-lore','new-fire-ceremony')
# --- batch 43 part 2 (2026-11-30): Africa, Oceania and Central Asia
C.update({'goree-house-of-slaves':'history','wessel-islands-kilwa-coins':'history archaeology anomalies','makassan-trepangers':'history',
'kondoa-rock-art':'archaeology religion','pulemelei-mound':'archaeology history','prince-philip-movement':'religion myth-legend history',
'saimaluu-tash':'archaeology religion','darvaza-crater':'science-cosmos anomalies','mes-aynak':'archaeology history religion','lake-eacham-yidyam':'myth-legend catastrophes science-cosmos'})
addt('myths-about-history','goree-house-of-slaves darvaza-crater')
addt('erased-from-history','goree-house-of-slaves')
addt('changed-understanding','goree-house-of-slaves makassan-trepangers')
addt('who-got-there-first','wessel-islands-kilwa-coins makassan-trepangers')
addt('out-of-place-artifacts','wessel-islands-kilwa-coins')
addt('trade-networks','wessel-islands-kilwa-coins makassan-trepangers mes-aynak')
addt('aboriginal-australia','wessel-islands-kilwa-coins makassan-trepangers lake-eacham-yidyam')
addt('ocean-voyagers','makassan-trepangers')
addt('island-southeast-asia','makassan-trepangers')
addt('first-art','kondoa-rock-art saimaluu-tash')
addt('rain-and-drought','kondoa-rock-art')
addt('giant-monuments','pulemelei-mound')
addt('pacific-wayfinding','pulemelei-mound')
addt('sacred-kingship','pulemelei-mound prince-philip-movement')
addt('millenarian-movements','prince-philip-movement john-frum')
addt('returning-saviours','prince-philip-movement john-frum')
addt('kings-who-became-gods','prince-philip-movement')
addt('steppe-empires','saimaluu-tash')
addt('sacred-rocks-and-mountains','saimaluu-tash kondoa-rock-art')
addt('underground-worlds','darvaza-crater')
addt('lost-evidence','darvaza-crater mes-aynak')
addt('silk-road','mes-aynak')
addt('repatriation-debates','mes-aynak')
addt('deep-oral-memory','lake-eacham-yidyam')
addt('volcanoes-and-memory','lake-eacham-yidyam')
addt('stories-proven-true','lake-eacham-yidyam')
addt('serpent-beings','lake-eacham-yidyam')
addt('divine-punishment','lake-eacham-yidyam naylamp-sican')
# --- batch 43 part 3 (2026-11-30): the long eighteenth century
C.update({'great-frost-1709':'history catastrophes science-cosmos','swedenborg-stockholm-fire':'religion anomalies history','cock-lane-ghost':'hoaxes anomalies history',
'count-saint-germain':'history religion anomalies','affair-of-the-necklace':'history hoaxes','pugachev-peter-iii':'history','dark-day-1780':'catastrophes anomalies religion history',
'tupac-amaru-ii-rebellion':'history','montgolfier-first-flight':'history science-cosmos','hutton-siccar-point':'science-cosmos history'})
addt('abrupt-climate-shocks','great-frost-1709')
addt('storms-that-changed-history','great-frost-1709')
addt('disasters-and-scapegoats','great-frost-1709')
addt('visionary-women','tupac-amaru-ii-rebellion')
addt('altered-states','swedenborg-stockholm-fire')
addt('otherworld-visits','swedenborg-stockholm-fire')
addt('scientists-and-the-occult','swedenborg-stockholm-fire')
addt('voices-of-doubt','swedenborg-stockholm-fire cock-lane-ghost')
addt('haunted-houses','cock-lane-ghost')
addt('poltergeists','cock-lane-ghost')
addt('hoaxes-exposed','cock-lane-ghost')
addt('children-as-witnesses','cock-lane-ghost')
addt('media-hoaxes','cock-lane-ghost')
addt('impostors-and-lost-heirs','count-saint-germain pugachev-peter-iii affair-of-the-necklace')
addt('elixirs-of-immortality','count-saint-germain')
addt('secret-societies','count-saint-germain')
addt('sleeping-heroes','count-saint-germain')
addt('royal-propaganda','affair-of-the-necklace')
addt('rumour-and-disinformation','affair-of-the-necklace')
addt('forged-documents','affair-of-the-necklace')
addt('resistance-to-empire','pugachev-peter-iii tupac-amaru-ii-rebellion')
addt('returning-saviours','pugachev-peter-iii tupac-amaru-ii-rebellion')
addt('slavic-worlds','pugachev-peter-iii')
addt('sky-omens','dark-day-1780')
addt('doomsday-dates','dark-day-1780')
addt('prophecies','dark-day-1780')
addt('andean-empires','tupac-amaru-ii-rebellion')
addt('ancient-flight','montgolfier-first-flight')
addt('tested-by-experiment','montgolfier-first-flight')
addt('seeing-what-we-expect','montgolfier-first-flight')
addt('scientific-revolution','montgolfier-first-flight hutton-siccar-point')
addt('deep-time-earth','hutton-siccar-point')
addt('dating-the-past','hutton-siccar-point')
addt('changed-understanding','hutton-siccar-point')
addt('flood-myths','hutton-siccar-point')
# --- batch 43 part 4 (2026-11-30): recent decades
C.update({'hubble-deep-field-1995':'science-cosmos','enceladus-plumes-2005':'science-cosmos aliens-ufo','pluto-reclassified-2006':'science-cosmos history',
'mh370-2014':'catastrophes anomalies history','starchild-skull':'aliens-ufo hoaxes anomalies','atacama-skeleton':'aliens-ufo anomalies archaeology',
'morristown-ufo-hoax-2009':'hoaxes aliens-ufo','ancient-apocalypse-2022':'lost-civilisations archaeology myth-legend','stonehenge-altar-stone':'archaeology history',
'k2-18b-dms':'science-cosmos aliens-ufo anomalies'})
addt('life-beyond-earth','enceladus-plumes-2005 k2-18b-dms')
addt('changed-understanding','pluto-reclassified-2006 stonehenge-altar-stone hubble-deep-field-1995')
addt('phantom-planets','pluto-reclassified-2006')
addt('disappearances','mh370-2014')
addt('sea-mysteries','mh370-2014')
addt('rumour-and-disinformation','mh370-2014')
addt('out-of-place-artifacts','starchild-skull')
addt('hoaxes-exposed','starchild-skull morristown-ufo-hoax-2009')
addt('mummies','atacama-skeleton')
addt('repatriation-debates','atacama-skeleton')
addt('mysterious-lights','morristown-ufo-hoax-2009')
addt('media-hoaxes','morristown-ufo-hoax-2009')
addt('seeing-what-we-expect','morristown-ufo-hoax-2009')
addt('lost-civilisations','ancient-apocalypse-2022')
addt('younger-dryas-debate','ancient-apocalypse-2022')
addt('fringe-theories','ancient-apocalypse-2022 starchild-skull')
addt('gobekli-cluster','ancient-apocalypse-2022')
addt('stone-circles','stonehenge-altar-stone')
addt('megalithic-europe','stonehenge-altar-stone')
addt('pathological-science','k2-18b-dms')
# --- batch 44 part 1 (2026-12-01): the Indian subcontinent
C.update({'aryabhata':'science-cosmos history','somnath-raid-1026':'history religion archaeology','bengal-famine-1770':'history catastrophes',
'adams-peak':'religion myth-legend','mahabalipuram-seven-pagodas':'archaeology myth-legend catastrophes lost-civilisations',
'padmanabhaswamy-vaults':'history religion myth-legend','chapati-movement-1857':'history anomalies','thuggee':'history myth-legend',
'jagannath-juggernaut':'religion history myth-legend','tipus-tiger':'history archaeology','indian-rope-trick':'hoaxes myth-legend'})
addt('south-asian-worlds','aryabhata somnath-raid-1026 bengal-famine-1770 adams-peak mahabalipuram-seven-pagodas padmanabhaswamy-vaults chapati-movement-1857 thuggee jagannath-juggernaut tipus-tiger indian-rope-trick delhi-iron-pillar kailasa konark-sun-temple hampi-vijayanagara nalanda taxila lothal-dockyard sigiriya ajanta-caves bhimbetka roopkund sunken-dwarka taj-mahal-tejo-mahalaya koh-i-noor-curse nine-unknown-men ashoka-edicts chola-srivijaya-1025 muziris-pattanam keezhadi lonar-crater jatinga-birds monkey-man-delhi bakhshali-zero mahabharata-kurukshetra ramayana sri-maha-bodhi tooth-relic rakhigarhi-genome dholavira harappan-script sarasvati-river priest-king-mohenjo-daro the-buddha samudra-manthan thomas-in-india sinauli-carts indus-valley')
addt('ancient-astronomy','aryabhata')
addt('eclipses-in-history','aryabhata')
addt('myths-that-travelled','aryabhata indian-rope-trick')
addt('holy-wars','somnath-raid-1026')
addt('myths-about-history','somnath-raid-1026 thuggee jagannath-juggernaut')
addt('royal-propaganda','somnath-raid-1026 tipus-tiger')
addt('rain-and-drought','bengal-famine-1770')
addt('disasters-and-scapegoats','bengal-famine-1770')
addt('knowledge-and-power','bengal-famine-1770 thuggee')
addt('sacred-rocks-and-mountains','adams-peak')
addt('earthly-paradises','adams-peak')
addt('sunken-cities','mahabalipuram-seven-pagodas')
addt('flood-myths','mahabalipuram-seven-pagodas')
addt('tsunami-memory','mahabalipuram-seven-pagodas')
addt('stories-proven-true','mahabalipuram-seven-pagodas')
addt('divine-punishment','mahabalipuram-seven-pagodas')
addt('lost-treasures','padmanabhaswamy-vaults')
addt('curses-and-hauntings','padmanabhaswamy-vaults')
addt('serpent-beings','padmanabhaswamy-vaults')
addt('rumour-and-disinformation','chapati-movement-1857 thuggee')
addt('resistance-to-empire','chapati-movement-1857 tipus-tiger')
addt('collective-experiences','chapati-movement-1857')
addt('secret-societies','thuggee')
addt('changed-understanding','thuggee')
addt('travellers-tales','jagannath-juggernaut indian-rope-trick')
addt('seeing-what-we-expect','jagannath-juggernaut indian-rope-trick')
addt('automata-and-robots','tipus-tiger')
addt('repatriation-debates','tipus-tiger')
addt('hoaxes-exposed','indian-rope-trick')
addt('media-hoaxes','indian-rope-trick')
addt('showmen-and-spectacle','indian-rope-trick')
# --- batch 44 part 2 (2026-12-01): 1000-1500 CE
C.update({'el-cid':'history myth-legend','shen-kuo-pearl':'science-cosmos aliens-ufo anomalies history','su-song-clock-tower':'science-cosmos history',
'gervase-1178-moon':'science-cosmos anomalies catastrophes','becket-murder-1170':'history religion','battle-of-hattin-1187':'history religion',
'rabban-bar-sauma':'history religion','great-famine-1315':'history catastrophes','william-tell':'myth-legend history','robin-hood':'myth-legend history'})
addt('myths-about-history','el-cid william-tell robin-hood becket-murder-1170')
addt('holy-wars','el-cid battle-of-hattin-1187')
addt('founding-ancestors','el-cid william-tell')
addt('chinese-worlds','shen-kuo-pearl su-song-clock-tower')
addt('ufo-encounters','shen-kuo-pearl')
addt('mysterious-lights','shen-kuo-pearl')
addt('deep-time-earth','shen-kuo-pearl')
addt('abrupt-climate-shocks','shen-kuo-pearl great-famine-1315')
addt('automata-and-robots','su-song-clock-tower')
addt('ancient-technology','su-song-clock-tower')
addt('ancient-astronomy','su-song-clock-tower')
addt('sky-omens','gervase-1178-moon')
addt('moon-myths','gervase-1178-moon')
addt('cosmic-impacts','gervase-1178-moon')
addt('seeing-what-we-expect','gervase-1178-moon')
addt('sacred-relics','becket-murder-1170 battle-of-hattin-1187')
addt('miracle-workers','becket-murder-1170')
addt('levant-crossroads','battle-of-hattin-1187')
addt('travellers-tales','rabban-bar-sauma')
addt('silk-road','rabban-bar-sauma')
addt('steppe-empires','rabban-bar-sauma')
addt('cannibalism-real-and-imagined','great-famine-1315')
addt('rain-and-drought','great-famine-1315')
addt('myths-that-travelled','william-tell')
addt('resistance-to-empire','william-tell robin-hood')
addt('medieval-legends-and-chronicles','el-cid gervase-1178-moon becket-murder-1170 battle-of-hattin-1187 great-famine-1315 william-tell robin-hood')
# --- batch 44 part 3 (2026-12-01): the 19th-20th centuries
C.update({'irish-great-famine':'history catastrophes science-cosmos','peshtigo-fire-1871':'catastrophes history anomalies','johnstown-flood-1889':'catastrophes history',
'galveston-hurricane-1900':'catastrophes history science-cosmos','dreyfus-affair':'history hoaxes','zinoviev-letter-1924':'history hoaxes',
'lizzie-borden-1892':'history myth-legend','villisca-axe-murders-1912':'history','kola-well-to-hell':'science-cosmos hoaxes myth-legend religion'})
addt('plagues-and-epidemics','irish-great-famine')
addt('disasters-and-scapegoats','irish-great-famine peshtigo-fire-1871 johnstown-flood-1889')
addt('myths-about-history','irish-great-famine peshtigo-fire-1871')
addt('divine-punishment','irish-great-famine')
addt('cosmic-impacts','peshtigo-fire-1871')
addt('fringe-theories','peshtigo-fire-1871')
addt('storms-that-changed-history','galveston-hurricane-1900 johnstown-flood-1889')
addt('knowledge-and-power','galveston-hurricane-1900 johnstown-flood-1889 dreyfus-affair')
addt('forged-documents','dreyfus-affair zinoviev-letter-1924')
addt('rumour-and-disinformation','dreyfus-affair zinoviev-letter-1924 kola-well-to-hell')
addt('hoaxes-exposed','zinoviev-letter-1924 kola-well-to-hell')
addt('cold-war-secrets','zinoviev-letter-1924 kola-well-to-hell')
addt('secrets-kept-for-decades','zinoviev-letter-1924')
addt('unsolved-crimes','lizzie-borden-1892 villisca-axe-murders-1912')
addt('modern-legends','lizzie-borden-1892 kola-well-to-hell')
addt('curses-and-hauntings','villisca-axe-murders-1912')
addt('underground-worlds','kola-well-to-hell')
addt('descents-to-the-underworld','kola-well-to-hell')
addt('media-hoaxes','kola-well-to-hell')
addt('internet-folklore','kola-well-to-hell')
addt('changed-understanding','kola-well-to-hell')
addt('industrial-age-disasters','peshtigo-fire-1871 johnstown-flood-1889 galveston-hurricane-1900 irish-great-famine')
# --- batch 44 part 4 (2026-12-01): ships lost around Southern Africa and beyond; anomalies in the data
C.update({'grosvenor-wreck-1782':'history','sao-jose-slave-ship-1794':'history archaeology','birkenhead-1852':'history myth-legend',
'ss-waratah-1909':'history anomalies catastrophes','ss-mendi-1917':'history catastrophes','uss-cyclops-1918':'history anomalies',
'joyita-1955':'history anomalies','pioneer-anomaly':'science-cosmos anomalies','oh-my-god-particle':'science-cosmos anomalies',
'52-hertz-whale':'science-cosmos anomalies'})
addt('southern-africa','grosvenor-wreck-1782 sao-jose-slave-ship-1794 birkenhead-1852 ss-waratah-1909 ss-mendi-1917')
addt('shipwrecks','grosvenor-wreck-1782 sao-jose-slave-ship-1794 birkenhead-1852 ss-waratah-1909 ss-mendi-1917 uss-cyclops-1918')
addt('sea-mysteries','ss-waratah-1909 uss-cyclops-1918 joyita-1955 52-hertz-whale')
addt('ghost-ships','joyita-1955')
addt('disappearances','ss-waratah-1909 uss-cyclops-1918 joyita-1955')
addt('bermuda-triangle-lore','uss-cyclops-1918')
addt('lost-treasures','grosvenor-wreck-1782 birkenhead-1852')
addt('travellers-tales','grosvenor-wreck-1782')
addt('hidden-peoples','grosvenor-wreck-1782')
addt('erased-from-history','sao-jose-slave-ship-1794 ss-mendi-1917')
addt('repatriation-debates','ss-mendi-1917')
addt('prophecies','ss-waratah-1909')
addt('myths-about-history','birkenhead-1852 ss-waratah-1909')
addt('strange-sounds','52-hertz-whale')
addt('changed-understanding','pioneer-anomaly')
addt('trade-networks','sao-jose-slave-ship-1794')
addt('southern-african-shipwrecks','grosvenor-wreck-1782 sao-jose-slave-ship-1794 birkenhead-1852 ss-waratah-1909 ss-mendi-1917 flying-dutchman')
addt('anomalies-in-the-data','pioneer-anomaly oh-my-god-particle 52-hertz-whale planet-vulcan wow-signal bloop polywater')
# --- batch 45 part 1 (2026-12-02): Byzantium, the Balkans and the Caucasus
C.update({'byzantine-iconoclasm':'history religion','basil-ii-blinding-1014':'history','sack-of-constantinople-1204':'history religion',
'image-of-edessa':'religion myth-legend','simeon-stylites':'religion history archaeology','skanderbeg':'history myth-legend',
'miorita':'myth-legend','ivan-terrible-library':'history myth-legend','saint-nino-robe':'religion myth-legend history'})
addt('byzantine-world','byzantine-iconoclasm basil-ii-blinding-1014 sack-of-constantinople-1204 image-of-edessa simeon-stylites ivan-terrible-library')
addt('image-wars','byzantine-iconoclasm image-of-edessa bamiyan-buddhas donation-of-constantine')
addt('balkan-crossroads','basil-ii-blinding-1014 skanderbeg miorita')
addt('caucasus-crossroads','saint-nino-robe')
addt('sacred-relics','image-of-edessa sack-of-constantinople-1204 saint-nino-robe')
addt('lost-libraries','ivan-terrible-library')
addt('lost-treasures','ivan-terrible-library sack-of-constantinople-1204')
addt('underground-worlds','ivan-terrible-library')
addt('knowledge-and-power','byzantine-iconoclasm')
addt('suppressed-beliefs','byzantine-iconoclasm')
addt('holy-wars','sack-of-constantinople-1204 skanderbeg')
addt('resistance-to-empire','skanderbeg')
addt('myths-about-history','basil-ii-blinding-1014 skanderbeg')
addt('royal-propaganda','basil-ii-blinding-1014')
addt('miracle-workers','simeon-stylites image-of-edessa saint-nino-robe')
addt('visionary-women','saint-nino-robe')
addt('origin-of-death','miorita')
addt('sleeping-heroes','skanderbeg')
addt('slavic-worlds','ivan-terrible-library')
addt('christianising-the-north','saint-nino-robe')
# --- batch 45 part 2 (2026-12-02): the 18th century
C.update({'marseille-plague-1720':'history catastrophes','black-hole-of-calcutta-1756':'history','franklin-kite-1752':'science-cosmos history',
'harrison-h4-longitude':'science-cosmos history','herschel-uranus-1781':'science-cosmos history','potemkin-villages-1787':'history hoaxes myth-legend',
'macartney-embassy-1793':'history','soulstealers-1768':'history myth-legend','louis-xvii-lost-dauphin':'history',
'mozart-salieri-poisoning':'history myth-legend','nader-shah-delhi-1739':'history','anna-goldi-1782':'history religion'})
addt('age-of-enlightenment','marseille-plague-1720 black-hole-of-calcutta-1756 franklin-kite-1752 harrison-h4-longitude herschel-uranus-1781 potemkin-villages-1787 macartney-embassy-1793 soulstealers-1768 louis-xvii-lost-dauphin mozart-salieri-poisoning nader-shah-delhi-1739 anna-goldi-1782 lisbon-1755 laki-1783 mary-toft cock-lane-ghost mechanical-turk mesmer montgolfier-first-flight pugachev-peter-iii south-sea-bubble-1720 beast-of-gevaudan')
addt('plagues-and-epidemics','marseille-plague-1720 mozart-salieri-poisoning')
addt('myths-about-history','black-hole-of-calcutta-1756 franklin-kite-1752 potemkin-villages-1787 mozart-salieri-poisoning macartney-embassy-1793')
addt('royal-propaganda','black-hole-of-calcutta-1756 potemkin-villages-1787')
addt('rumour-and-disinformation','potemkin-villages-1787 soulstealers-1768 mozart-salieri-poisoning')
addt('scientific-revolution','franklin-kite-1752 harrison-h4-longitude herschel-uranus-1781')
addt('tested-by-experiment','franklin-kite-1752 harrison-h4-longitude')
addt('rejected-pioneers','harrison-h4-longitude')
addt('seeing-what-we-expect','herschel-uranus-1781')
addt('ancient-astronomy','herschel-uranus-1781')
addt('chinese-worlds','macartney-embassy-1793 soulstealers-1768')
addt('collective-experiences','soulstealers-1768')
addt('witch-hunts','soulstealers-1768 anna-goldi-1782')
addt('moral-panics-and-warnings','soulstealers-1768')
addt('impostors-and-lost-heirs','louis-xvii-lost-dauphin')
addt('stories-proven-true','louis-xvii-lost-dauphin')
addt('sleeping-heroes','louis-xvii-lost-dauphin')
addt('lost-treasures','nader-shah-delhi-1739')
addt('south-asian-worlds','nader-shah-delhi-1739 black-hole-of-calcutta-1756')
addt('iranian-worlds','nader-shah-delhi-1739')
addt('knowledge-and-power','anna-goldi-1782 soulstealers-1768')
addt('changed-understanding','black-hole-of-calcutta-1756 marseille-plague-1720 louis-xvii-lost-dauphin macartney-embassy-1793')
addt('disasters-and-scapegoats','marseille-plague-1720')
addt('wild-people-of-the-woods','victor-of-aveyron')
# --- batch 45 part 3 (2026-12-02): Tibet in fact and fantasy; Newfoundland, Bermuda and Jamaica
C.update({'schafer-tibet-expedition-1938':'history','iron-man-buddha-from-space':'anomalies hoaxes science-cosmos','lobsang-rampa-third-eye':'hoaxes history',
'milarepa':'religion myth-legend history','tibetan-sky-burial':'religion history','mount-kailash':'religion myth-legend',
'shanawdithit-beothuk':'history','sea-venture-1609':'history catastrophes','morant-bay-rebellion-1865':'history','bonny-and-read-1720':'history myth-legend'})
addt('tibet-in-the-western-imagination','schafer-tibet-expedition-1938 iron-man-buddha-from-space lobsang-rampa-third-eye shambhala yeti')
addt('himalayan-kingdoms','schafer-tibet-expedition-1938 milarepa tibetan-sky-burial mount-kailash')
addt('sacred-rocks-and-mountains','mount-kailash')
addt('miracle-workers','milarepa')
addt('literary-forgeries','lobsang-rampa-third-eye')
addt('hoaxes-exposed','lobsang-rampa-third-eye iron-man-buddha-from-space')
addt('altered-states','lobsang-rampa-third-eye milarepa')
addt('sky-stones','iron-man-buddha-from-space')
addt('out-of-place-artifacts','iron-man-buddha-from-space')
addt('secret-societies','schafer-tibet-expedition-1938')
addt('fringe-theories','schafer-tibet-expedition-1938 iron-man-buddha-from-space')
addt('science-gone-wrong','schafer-tibet-expedition-1938')
addt('hidden-kingdoms','schafer-tibet-expedition-1938 iron-man-buddha-from-space')
addt('native-north-america','shanawdithit-beothuk')
addt('erased-from-history','shanawdithit-beothuk')
addt('genetic-migrations','shanawdithit-beothuk')
addt('repatriation-debates','shanawdithit-beothuk')
addt('caribbean-worlds','sea-venture-1609 morant-bay-rebellion-1865 bonny-and-read-1720')
addt('shipwrecks','sea-venture-1609')
addt('bermuda-triangle-lore','sea-venture-1609')
addt('storms-that-changed-history','sea-venture-1609')
addt('slave-revolts-and-maroons','morant-bay-rebellion-1865')
addt('resistance-to-empire','morant-bay-rebellion-1865')
addt('warrior-women','bonny-and-read-1720')
addt('myths-about-history','bonny-and-read-1720')
addt('pirates-and-privateers','bonny-and-read-1720 blackbeard-1718 port-royal sea-venture-1609')
addt('death-rites','tibetan-sky-burial vampire-burials')
# --- batch 45 part 4 (2026-12-02): the first five centuries CE
C.update({'historical-jesus':'history religion','star-of-bethlehem':'religion science-cosmos myth-legend','milvian-bridge-vision-312':'history religion',
'roman-dodecahedra':'archaeology anomalies','hero-aeolipile':'science-cosmos history','dura-europos':'archaeology history religion',
'notovitch-jesus-in-india':'hoaxes religion','valerian-captured-260':'history','roman-embassy-han-166':'history',
'yellow-turban-rebellion-184':'history religion','antinous-deified-130':'history religion'})
addt('first-centuries-ce','historical-jesus star-of-bethlehem milvian-bridge-vision-312 roman-dodecahedra hero-aeolipile dura-europos valerian-captured-260 roman-embassy-han-166 yellow-turban-rebellion-184 antinous-deified-130')
addt('classical-world','milvian-bridge-vision-312 roman-dodecahedra hero-aeolipile dura-europos valerian-captured-260 antinous-deified-130')
addt('sky-omens','star-of-bethlehem milvian-bridge-vision-312')
addt('ancient-astronomy','star-of-bethlehem')
addt('bible-and-archaeology','historical-jesus star-of-bethlehem dura-europos')
addt('contested-texts','historical-jesus notovitch-jesus-in-india')
addt('hidden-scriptures','notovitch-jesus-in-india')
addt('literary-forgeries','notovitch-jesus-in-india')
addt('hoaxes-exposed','notovitch-jesus-in-india')
addt('himalayan-kingdoms','notovitch-jesus-in-india')
addt('myths-that-travelled','notovitch-jesus-in-india')
addt('out-of-place-artifacts','roman-dodecahedra')
addt('ancient-technology','hero-aeolipile roman-dodecahedra')
addt('automata-and-robots','hero-aeolipile')
addt('levant-crossroads','dura-europos')
addt('iranian-worlds','valerian-captured-260 dura-europos')
addt('royal-propaganda','valerian-captured-260 milvian-bridge-vision-312')
addt('silk-road','roman-embassy-han-166')
addt('trade-networks','roman-embassy-han-166')
addt('chinese-worlds','roman-embassy-han-166 yellow-turban-rebellion-184')
addt('millenarian-movements','yellow-turban-rebellion-184')
addt('kings-who-became-gods','antinous-deified-130')
addt('star-lore','antinous-deified-130 star-of-bethlehem')
addt('human-sacrifice','antinous-deified-130')
addt('world-ages-and-resets','yellow-turban-rebellion-184')
addt('changed-understanding','dura-europos')
addt('image-wars','dura-europos')
# --- batch 46 part 1 (2026-12-12): Persia and the Armenian highlands
C.update({'rostam-and-sohrab':'myth-legend','nowruz':'myth-legend religion science-cosmos','mazdak-movement':'history religion',
'jalali-calendar-1079':'science-cosmos history','rumi-and-shams':'religion history','towers-of-silence':'religion history archaeology',
'chogha-zanbil':'archaeology history','takht-e-soleyman':'archaeology religion myth-legend','bam-earthquake-2003':'catastrophes history archaeology',
'execution-of-the-bab-1850':'religion history','hayk-and-bel':'myth-legend'})
addt('iranian-worlds','rostam-and-sohrab nowruz mazdak-movement jalali-calendar-1079 rumi-and-shams towers-of-silence chogha-zanbil takht-e-soleyman bam-earthquake-2003 execution-of-the-bab-1850')
addt('father-son-combat','rostam-and-sohrab')
addt('founding-ancestors','hayk-and-bel')
addt('caucasus-crossroads','hayk-and-bel')
addt('star-lore','hayk-and-bel')
addt('giants-and-little-people','hayk-and-bel')
addt('resistance-to-empire','hayk-and-bel')
addt('sun-cults','nowruz')
addt('ancient-astronomy','nowruz jalali-calendar-1079')
addt('dating-the-past','jalali-calendar-1079 hayk-and-bel')
addt('islamic-golden-age','jalali-calendar-1079')
addt('world-ages-and-resets','nowruz')
addt('suppressed-beliefs','mazdak-movement execution-of-the-bab-1850')
addt('myths-about-history','mazdak-movement jalali-calendar-1079 rumi-and-shams')
addt('disappearances','rumi-and-shams')
addt('altered-states','rumi-and-shams')
addt('death-rites','towers-of-silence')
addt('vanished-species','towers-of-silence')
addt('mesopotamia-and-anatolia','chogha-zanbil rumi-and-shams')
addt('giant-monuments','chogha-zanbil')
addt('decipherments','chogha-zanbil')
addt('sacred-relics','takht-e-soleyman')
addt('underground-worlds','takht-e-soleyman')
addt('earthquake-lore','bam-earthquake-2003')
addt('silk-road','bam-earthquake-2003')
addt('water-engineering','bam-earthquake-2003')
addt('divine-punishment','bam-earthquake-2003')
addt('millenarian-movements','execution-of-the-bab-1850')
addt('returning-saviours','execution-of-the-bab-1850')
addt('miracle-workers','execution-of-the-bab-1850')
addt('doomsday-dates','execution-of-the-bab-1850')
# --- batch 46 part 2 (2026-12-12): prophets, awakenings and the end of the world, c. 1770-1900
addt('father-son-combat','cu-chulainn oedipus arthur')
C.update({'millerites-great-disappointment-1844':'religion history','golden-plates-1827':'religion history','kinderhook-plates-1843':'hoaxes religion archaeology',
'joanna-southcott-box':'religion history','ann-lee-shakers-1774':'religion history','tenskwatawa-eclipse-1806':'history science-cosmos religion',
'curse-of-tippecanoe':'myth-legend anomalies','handsome-lake-1799':'religion history','mahdi-of-sudan-1881':'history religion',
'pai-marire-1862':'religion history','nat-turner-1831':'history religion science-cosmos','birsa-munda-1899':'history religion'})
addt('prophets-and-awakenings','millerites-great-disappointment-1844 golden-plates-1827 kinderhook-plates-1843 joanna-southcott-box ann-lee-shakers-1774 tenskwatawa-eclipse-1806 handsome-lake-1799 mahdi-of-sudan-1881 pai-marire-1862 nat-turner-1831 birsa-munda-1899 execution-of-the-bab-1850 taiping-rebellion nongqawuse ghost-dance canudos-war kimpa-vita sabbatai-zevi fox-sisters')
addt('doomsday-dates','millerites-great-disappointment-1844 joanna-southcott-box')
addt('millenarian-movements','millerites-great-disappointment-1844 tenskwatawa-eclipse-1806 handsome-lake-1799 mahdi-of-sudan-1881 pai-marire-1862 birsa-munda-1899 ann-lee-shakers-1774')
addt('returning-saviours','mahdi-of-sudan-1881 joanna-southcott-box ann-lee-shakers-1774 millerites-great-disappointment-1844')
addt('prophecies','millerites-great-disappointment-1844 joanna-southcott-box tenskwatawa-eclipse-1806 curse-of-tippecanoe')
addt('visionary-women','joanna-southcott-box ann-lee-shakers-1774')
addt('hidden-scriptures','golden-plates-1827')
addt('contested-texts','golden-plates-1827 nat-turner-1831')
addt('old-world-inscriptions-in-america','golden-plates-1827 kinderhook-plates-1843')
addt('outsider-builder-claims','golden-plates-1827 kinderhook-plates-1843')
addt('forged-documents','kinderhook-plates-1843')
addt('hoaxes-exposed','kinderhook-plates-1843')
addt('tested-by-experiment','kinderhook-plates-1843')
addt('lost-treasures','joanna-southcott-box')
addt('altered-states','ann-lee-shakers-1774 handsome-lake-1799')
addt('eclipses-in-history','tenskwatawa-eclipse-1806 nat-turner-1831')
addt('sky-omens','tenskwatawa-eclipse-1806 nat-turner-1831')
addt('native-north-america','tenskwatawa-eclipse-1806 handsome-lake-1799 curse-of-tippecanoe')
addt('resistance-to-empire','tenskwatawa-eclipse-1806 mahdi-of-sudan-1881 pai-marire-1862 birsa-munda-1899')
addt('curses-and-hauntings','curse-of-tippecanoe')
addt('strange-coincidences','curse-of-tippecanoe')
addt('seeing-what-we-expect','curse-of-tippecanoe')
addt('modern-legends','curse-of-tippecanoe')
addt('witch-hunts','handsome-lake-1799')
addt('sahel-kingdoms','mahdi-of-sudan-1881')
addt('horn-of-africa','mahdi-of-sudan-1881')
addt('holy-wars','mahdi-of-sudan-1881')
addt('lost-evidence','mahdi-of-sudan-1881')
addt('ocean-voyagers','pai-marire-1862')
addt('bulletproof-magic','pai-marire-1862')
addt('shipwrecks','pai-marire-1862')
addt('slave-revolts-and-maroons','nat-turner-1831')
addt('volcanoes-and-memory','nat-turner-1831')
addt('south-asian-worlds','birsa-munda-1899')
addt('miracle-workers','birsa-munda-1899 tenskwatawa-eclipse-1806')
addt('suppressed-beliefs','pai-marire-1862')
# --- batch 46 part 3 (2026-12-12): the 21st century
C.update({'rosetta-philae-2014':'science-cosmos aliens-ufo','notre-dame-fire-2019':'history catastrophes religion','cheyava-falls-2024':'science-cosmos aliens-ufo',
'blc1-signal-2020':'science-cosmos aliens-ufo','nineveh-under-jonahs-shrine-2017':'archaeology history religion','stephenville-lights-2008':'aliens-ufo',
'trappist-1-2017':'science-cosmos aliens-ufo','gobekli-vulture-stone-2017':'archaeology anomalies catastrophes lost-civilisations','aatip-revealed-2017':'aliens-ufo history',
'bennu-sample-2023':'science-cosmos'})
addt('twenty-first-century','rosetta-philae-2014 notre-dame-fire-2019 cheyava-falls-2024 blc1-signal-2020 nineveh-under-jonahs-shrine-2017 stephenville-lights-2008 trappist-1-2017 aatip-revealed-2017 bennu-sample-2023 bam-earthquake-2003')
addt('life-beyond-earth','rosetta-philae-2014 cheyava-falls-2024 blc1-signal-2020 trappist-1-2017 bennu-sample-2023')
addt('how-life-began','rosetta-philae-2014 bennu-sample-2023 cheyava-falls-2024')
addt('contact-attempts','blc1-signal-2020 trappist-1-2017')
addt('anomalies-in-the-data','blc1-signal-2020')
addt('seeing-what-we-expect','blc1-signal-2020 stephenville-lights-2008 gobekli-vulture-stone-2017')
addt('changed-understanding','rosetta-philae-2014 cheyava-falls-2024')
addt('rumour-and-disinformation','notre-dame-fire-2019')
addt('prophecies','notre-dame-fire-2019')
addt('sacred-relics','notre-dame-fire-2019')
addt('lost-evidence','nineveh-under-jonahs-shrine-2017')
addt('mesopotamia-and-anatolia','nineveh-under-jonahs-shrine-2017 gobekli-vulture-stone-2017')
addt('bible-and-archaeology','nineveh-under-jonahs-shrine-2017')
addt('accidental-discoveries','nineveh-under-jonahs-shrine-2017')
addt('image-wars','nineveh-under-jonahs-shrine-2017')
addt('hidden-tombs','nineveh-under-jonahs-shrine-2017')
addt('ufo-encounters','stephenville-lights-2008')
addt('mysterious-lights','stephenville-lights-2008')
addt('radar-cases','stephenville-lights-2008')
addt('official-ufo-investigations','aatip-revealed-2017')
addt('secrets-kept-for-decades','aatip-revealed-2017')
addt('cold-war-secrets','aatip-revealed-2017')
addt('gobekli-cluster','gobekli-vulture-stone-2017')
addt('younger-dryas-debate','gobekli-vulture-stone-2017')
addt('cosmic-impacts','gobekli-vulture-stone-2017 bennu-sample-2023')
addt('ancient-astronomy','gobekli-vulture-stone-2017')
addt('star-lore','gobekli-vulture-stone-2017')
addt('hunter-gatherer-monuments','gobekli-vulture-stone-2017')
addt('death-rites','gobekli-vulture-stone-2017')
addt('giant-birds','gobekli-vulture-stone-2017')
addt('near-misses','bennu-sample-2023')
