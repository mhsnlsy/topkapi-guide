# Extra objects for the 3D model that are NOT numbers of the Yedikıta plan (1-115).
# Source: the Topkapı Palace plan with legend (Wikimedia Commons "Topkapi Palace plan.svg", scan and legend
# by Gryffindor, vector by Gothika). Its numbering differs from ours, so these objects carry no number: they appear
# in the 3D model only (like the service building beside the Cooks' Mosque), not in the numbered index.
# Positions: that plan was registered on ours with a similarity transform (Gate of Salutation, Gate of Felicity,
# Divan, Outer Treasury, Beşir Ağa Mosque, kitchen row); small items in the Second Courtyard were shifted so that the
# cistern marker already in the model matches. Positions are therefore approximate (about +-10 m).
# Each item: id, names (tr, en, es), polygon(s) in plan coordinates, model type (tip, h), bullets (tr, en, es).

def U(tr,en,es): return dict(tr=tr,en=en,es=es)

# kitchen units (our row of ten 58-unit bays, x 1152-1216, numbered 1..10 from the north) -> source legend 25..32 (west to east)
def bay(a,b): return [[[1152,1290+58*(a-1)],[1216,1290+58*(a-1)],[1216,1290+58*b],[1152,1290+58*b]]]
MUT_TR="Saray mutfaklarının (Matbah-ı Âmire) sıralı birimlerinden biri."
MUT_EN="One of the bays of the palace kitchens (Matbah-ı Âmire)."
MUT_ES="Una de las crujías de las cocinas del palacio (Matbah-ı Âmire)."

X=[
 dict(id='src-cellat',a=U("Cellât Çeşmesi","Executioner's Fountain (Cellât Çeşmesi)","Fuente del Verdugo (Cellât Çeşmesi)"),
  r=[[[844,2306],[845,2288],[858,2289],[857,2307]]],tp=('p',12),
  b=U("Birinci Avlu'da, Bâbüsselâm'a yakın küçük bir çeşme. Geleneğe göre cellât, bir infazdan sonra ellerini ve aletlerini burada yıkardı.",
      "A small fountain in the First Courtyard, near the Gate of Salutation. By tradition, the executioner washed his hands and tools here after an execution.",
      "Una pequeña fuente en el Primer Patio, cerca de la Puerta del Saludo. Según la tradición, el verdugo se lavaba aquí las manos y los instrumentos después de una ejecución.")),
 dict(id='src-tulumba-kapisi',a=U("Tulumba Kapısı","Gate to the Palace Pumps (Tulumba Kapısı)","Puerta de las Bombas del Palacio (Tulumba Kapısı)"),
  r=[[[997,2191],[998,2179],[1025,2181],[1024,2192]]],tp=('g',24),
  b=U("Saray tulumbalarının bulunduğu bölüme açılan kapı. Tulumba, yangın söndürmekte kullanılan el pompasıdır. Konumu yaklaşıktır.",
      "The gate to the area of the palace pumps. A tulumba is a hand pump used to fight fires. Its position is approximate.",
      "La puerta que daba a la zona de las bombas del palacio. La tulumba es una bomba manual que se usaba contra los incendios. Su posición es aproximada.")),
 dict(id='src-selam-tasi',a=U("Selâm Taşı","Greeting Stone (Selâm Taşı)","Piedra del Saludo (Selâm Taşı)"),
  r=[[[733,1929],[733,1918],[745,1918],[744,1930]]],tp=('p',5),
  b=U("İkinci Avlu'da, Bâbüsselâm'dan açılan yolların başında işaretli taş.",
      "A stone marked in the Second Courtyard, where the paths from the Gate of Salutation begin.",
      "Una piedra señalada en el Segundo Patio, donde empiezan los caminos que parten de la Puerta del Saludo.")),
 dict(id='src-kuyu',a=U("Eski Kuyu","Old Well","Pozo antiguo"),
  r=[[[848,1675],[848,1664],[859,1665],[859,1676]]],tp=('p',4),
  b=U("İkinci Avlu'da, sarnıç kalıntısının yanındaki eski kuyu.",
      "An old well in the Second Courtyard, beside the cistern remains.",
      "Un pozo antiguo en el Segundo Patio, junto a los restos de la cisterna.")),
 dict(id='src-nisan-tasi',a=U("Nişan Taşı","Target Stone (Nişan Taşı)","Piedra de tiro (Nişan Taşı)"),
  r=[[[689,1353],[689,1342],[700,1342],[700,1354]]],tp=('p',9),
  b=U("İkinci Avlu'da, Bâbüssaâde'ye doğru işaretli nişan taşı.",
      "A target stone marked in the Second Courtyard, towards the Gate of Felicity.",
      "Una piedra de tiro señalada en el Segundo Patio, hacia la Puerta de la Felicidad.")),
 dict(id='src-sohum-aniti',a=U("Sohum Anıtı","Sukhum Monument (Sohum Anıtı)","Monumento de Sujumi (Sohum Anıtı)"),
  r=[[[837,1551],[838,1531],[850,1531],[849,1552]]],tp=('p',10),
  b=U("İkinci Avlu'da, planda Sohum Anıtı olarak işaretli anıt. Sohum, Karadeniz kıyısında bir liman kentidir.",
      "A monument in the Second Courtyard, marked on the plan as the Sukhum monument. Sukhum is a port town on the Black Sea coast.",
      "Un monumento en el Segundo Patio, señalado en el plano como monumento de Sujumi. Sujumi es una ciudad portuaria de la costa del Mar Negro.")),
 dict(id='src-arabalar-kapisi',a=U("Arabalar Kapısı","Carriage Gate (Arabalar Kapısı)","Puerta de los Carruajes (Arabalar Kapısı)"),
  r=[[[435,1628],[437,1604],[454,1605],[453,1629]]],tp=('g',26),
  b=U("İkinci Avlu'nun batı ucunda, Harem'e açılan kapı. Harem'in arabaları buradan geçerdi.",
      "The gate at the west end of the Second Courtyard that opens into the Harem. The Harem's carriages passed through it.",
      "La puerta del extremo oeste del Segundo Patio que da al Harén. Por ella pasaban los carruajes del Harén.")),
 dict(id='src-revaklar',a=U("Kitabeli Eski Revaklar","Arcades with Old Inscriptions","Arcadas con inscripciones antiguas"),
  r=[[[401,1976],[453,1629],[466,1630],[415,1977]]],tp=('r',22),
  b=U("İkinci Avlu'nun batı kenarında, eski kitabeler taşıyan revaklar.",
      "Arcades along the west edge of the Second Courtyard that carry old inscriptions.",
      "Arcadas del borde oeste del Segundo Patio que conservan inscripciones antiguas.")),
 dict(id='src-cenaze-ic',a=U("Cenaze Kapısı (iç kapı)","Death Gate, inner gate (Cenaze Kapısı)","Puerta de la Muerte, puerta interior (Cenaze Kapısı)"),
  r=[[[306,2064],[320,2064],[320,2088],[306,2088]]],tp=('g',24),
  b=U("Bir planda iki Cenaze Kapısı gösterilir: biri iç, biri dış kapı. Bu kayıt iç kapıdır; konumu yaklaşıktır.",
      "One plan shows two Death Gates, an inner one and an outer one. This entry is the inner gate; its position is approximate.",
      "Un plano muestra dos Puertas de la Muerte, una interior y otra exterior. Esta entrada es la puerta interior; su posición es aproximada.")),
 dict(id='src-yazicilar',a=U("Yazıcılar Odası","Scribes' Chamber","Sala de los escribas"),
  r=[[[532,1454],[578,1454],[578,1500],[532,1500]]],tp=('d',34),
  b=U("Kubbealtı'nın üç kubbeli biriminden biri; Divan kâtiplerinin (yazıcıların) odası.",
      "One of the three domed units of the Domed Chamber; the room of the Council's scribes.",
      "Una de las tres unidades abovedadas de la Sala de la Cúpula; la sala de los escribas del Consejo.")),
 # kitchens, legend 25..32 (west -> east) = our bays from the south end northwards
 dict(id='src-mutfak-25',kut=1,a=U("Padişah, Şehzade ve Valide Sultan Mutfakları","Kitchens of the Sultans, Princes and Valide Sultan","Cocinas de los sultanes, los príncipes y la valide sultana"),
  r=bay(9,10),tp=('m',30),b=U(MUT_TR+" Padişahın, şehzadelerin ve Valide Sultan'ın yemekleri burada hazırlanırdı.",MUT_EN+" The meals of the sultans, the princes and the Valide Sultan were prepared here.",MUT_ES+" Aquí se preparaban las comidas de los sultanes, los príncipes y la valide sultana.")),
 dict(id='src-mutfak-26',kut=1,a=U("Harem Kadınları Mutfağı","Harem Women's Kitchen","Cocina de las mujeres del Harén"),
  r=bay(8,8),tp=('m',30),b=U(MUT_TR+" Harem kadınlarının mutfağıdır.",MUT_EN+" The kitchen of the women of the Harem.",MUT_ES+" La cocina de las mujeres del Harén.")),
 dict(id='src-mutfak-27',kut=1,a=U("Nöbetçiler Mutfağı","Sentries' Kitchen","Cocina de los centinelas"),
  r=bay(7,7),tp=('m',30),b=U(MUT_TR+" Nöbetçi askerlerin mutfağıdır.",MUT_EN+" The kitchen of the sentries.",MUT_ES+" La cocina de los centinelas.")),
 dict(id='src-mutfak-28',kut=1,a=U("Divan Mutfağı","Divan Kitchen","Cocina del Diván"),
  r=bay(6,6),tp=('m',30),b=U(MUT_TR+" Divan toplantıları için yemek hazırlanan mutfaktır.",MUT_EN+" The kitchen that prepared meals for the Council sessions.",MUT_ES+" La cocina que preparaba las comidas de las sesiones del Consejo.")),
 dict(id='src-mutfak-29',kut=1,a=U("İç Oğlanlar (Page) Mutfağı","Pages' Kitchen","Cocina de los pajes"),
  r=bay(5,5),tp=('m',30),b=U(MUT_TR+" Enderun'daki iç oğlanların (page) mutfağıdır.",MUT_EN+" The kitchen of the pages of the Inner Palace.",MUT_ES+" La cocina de los pajes del Palacio Interior.")),
 dict(id='src-mutfak-30',kut=1,a=U("Hizmetliler Mutfağı","Servants' Kitchen","Cocina de los sirvientes"),
  r=bay(4,4),tp=('m',30),b=U(MUT_TR+" Saray hizmetlilerinin mutfağıdır.",MUT_EN+" The kitchen of the palace servants.",MUT_ES+" La cocina de los sirvientes del palacio.")),
 dict(id='src-mutfak-31',kut=1,a=U("Harem Hizmetindeki Kadınların Mutfağı","Kitchen of the Women Serving the Harem","Cocina de las mujeres al servicio del Harén"),
  r=bay(3,3),tp=('m',30),b=U(MUT_TR+" Harem'e hizmet eden kadınlar için ayrılmış mutfaktır.",MUT_EN+" The kitchen set aside for the women who served the Harem.",MUT_ES+" La cocina reservada a las mujeres que servían en el Harén.")),
 dict(id='src-mutfak-32',kut=1,a=U("Divan Memurları Mutfağı, Kahve ve Tatlı Odası","Divan Officials' Kitchen, Coffee and Pastry Room","Cocina de los funcionarios del Diván, sala de café y pastelería"),
  r=bay(1,2),tp=('m',30),b=U(MUT_TR+" Divan memurlarının mutfağı; kahve ve tatlı hazırlanan oda da buradadır.",MUT_EN+" The kitchen of the Divan officials, with the room where coffee and pastries were prepared.",MUT_ES+" La cocina de los funcionarios del Diván, con la sala donde se preparaban el café y la pastelería.")),
 dict(id='src-asci-yatakhane',a=U("Aşçı Çırakları ve Bulaşıkçı Koğuşu","Dormitory of the Apprentice Cooks and Dishwashers","Dormitorio de los aprendices de cocinero y los lavaplatos"),
  r=[[[1074,1654],[1074,1416],[1124,1416],[1124,1654]]],tp=('f',22),
  b=U("Mutfak sırasının İkinci Avlu'ya bakan yüzünde, aşçı çıraklarının ve bulaşıkçıların kaldığı koğuş.",
      "The dormitory of the apprentice cooks and dishwashers, on the side of the kitchen row that faces the Second Courtyard.",
      "El dormitorio de los aprendices de cocinero y los lavaplatos, en el lado de la hilera de cocinas que da al Segundo Patio.")),
 dict(id='src-kalayci',a=U("Kalaycıhane","Tin Foundry (Kalaycıhane)","Fundición de estaño (Kalaycıhane)"),
  r=[[[1074,1803],[1074,1662],[1124,1662],[1124,1803]]],tp=('f',18),
  b=U("Saray mutfaklarına bağlı kalay atölyesi; mutfak kapları için kalay burada işlenirdi.",
      "The tin workshop of the palace kitchens, where tin was worked for the cooking vessels.",
      "El taller de estaño de las cocinas del palacio, donde se trabajaba el estaño para los utensilios de cocina.")),
 dict(id='src-mutfak-alani',a=U("Mutfak Hizmetlilerinin Alanı","Area Used by the Kitchen Servants","Zona usada por los sirvientes de las cocinas"),
  r=[[[1030,1890],[1140,1890],[1140,2150],[1030,2150]]],tp=('p',1.2),
  b=U("Mutfak sırasının batı ucunda, mutfak hizmetlilerinin kullandığı açık alan.",
      "The open ground at the end of the kitchen row used by the kitchen servants.",
      "El terreno abierto, al final de la hilera de cocinas, que usaban los sirvientes de las cocinas.")),
]

# Notes appended to numbered entries (tr, en). Mirrors guncel.EK.
NOT={
 3:[("Başka bir planda saray tulumbaları (yangın pompaları) Birinci Avlu'nun bu kesiminde gösterilir.","Another plan marks the palace pumps (fire pumps) in this part of the First Courtyard.","Otro plano señala en esta parte del Primer Patio las bombas del palacio (bombas contra incendios).")],
 6:[("3B modelde mutfaklar tek tek ayrılmıştır: Padişah, Harem, nöbetçiler, Divan, iç oğlanlar, hizmetliler ve Harem hizmetindeki kadınların mutfakları ile Divan memurlarının mutfağı.","In the 3D model the kitchens are shown bay by bay: the kitchens of the Sultan, the Harem, the sentries, the Divan, the pages, the servants, the women serving the Harem, and the Divan officials.","En el modelo 3D las cocinas se muestran crujía por crujía: las de los sultanes, el Harén, los centinelas, el Diván, los pajes, los sirvientes, las mujeres al servicio del Harén y los funcionarios del Diván.")],
 24:[("Bir planda iki Cenaze Kapısı gösterilir, biri iç biri dış kapıdır.","One plan shows two Death Gates, an inner and an outer one.","Un plano muestra dos Puertas de la Muerte, una interior y otra exterior.")],
 25:[("Başka bir planda bu kenar boyunca uzanan yükseltilmiş şerit yalnızca teras olarak işaretlidir.","Another plan marks the raised strip along this side simply as a terrace.","Otro plano señala la franja elevada a lo largo de este lado simplemente como una terraza.")],
}

# Halberdiers: in the model plan numbers 14-19 are drawn as ONE barracks.
KISLA_AD=U("Zülüflü Baltacılar Kışlası","Halberdiers' Barracks (Zülüflü Baltacılar Kışlası)","Cuartel de los alabarderos de largos mechones (Zülüflü Baltacılar Kışlası)")
KISLA_GIRIS=U("Planda 14–19 numaralı yapılar tek bir kışla topluluğudur: ocak, koğuş, mescit, külhan, hamam ve dinlenme salonu.",
              "Plan numbers 14–19 together form one barracks complex: the quarters, dormitory, mosque, furnace, bath and staff room.",
              "Los números 14–19 del plano forman un único complejo de cuartel: los aposentos, el dormitorio, la mezquita, el horno, el baño y la sala de descanso.")
# Extra objects for the 3D model that are NOT numbers of the Yedikıta plan (1-115).
# Source: the Topkapı Palace plan with legend (Wikimedia Commons "Topkapi Palace plan.svg", scan and legend
# by Gryffindor, vector by Gothika). Its numbering differs from ours, so these objects carry no number: they appear
# in the 3D model only (like the service building beside the Cooks' Mosque), not in the numbered index.
# Positions: that plan was registered on ours with a similarity transform (Gate of Salutation, Gate of Felicity,
# Divan, Outer Treasury, Beşir Ağa Mosque, kitchen row); small items in the Second Courtyard were shifted so that the
# cistern marker already in the model matches. Positions are therefore approximate (about +-10 m).
# Each item: id, names (tr, en, es), polygon(s) in plan coordinates, model type (tip, h), bullets (tr, en, es).

def U(tr,en,es): return dict(tr=tr,en=en,es=es)

# kitchen units (our row of ten 58-unit bays, x 1152-1216, numbered 1..10 from the north) -> source legend 25..32 (west to east)
def bay(a,b): return [[[1152,1290+58*(a-1)],[1216,1290+58*(a-1)],[1216,1290+58*b],[1152,1290+58*b]]]
MUT_TR="Saray mutfaklarının (Matbah-ı Âmire) sıralı birimlerinden biri."
MUT_EN="One of the bays of the palace kitchens (Matbah-ı Âmire)."
MUT_ES="Una de las crujías de las cocinas del palacio (Matbah-ı Âmire)."

X=[
 dict(id='src-cellat',a=U("Cellât Çeşmesi","Executioner's Fountain (Cellât Çeşmesi)","Fuente del Verdugo (Cellât Çeşmesi)"),
  r=[[[844,2306],[845,2288],[858,2289],[857,2307]]],tp=('p',12),
  b=U("Birinci Avlu'da, Bâbüsselâm'a yakın küçük bir çeşme. Geleneğe göre cellât, bir infazdan sonra ellerini ve aletlerini burada yıkardı.",
      "A small fountain in the First Courtyard, near the Gate of Salutation. By tradition, the executioner washed his hands and tools here after an execution.",
      "Una pequeña fuente en el Primer Patio, cerca de la Puerta del Saludo. Según la tradición, el verdugo se lavaba aquí las manos y los instrumentos después de una ejecución.")),
 dict(id='src-tulumba-kapisi',a=U("Tulumba Kapısı","Gate to the Palace Pumps (Tulumba Kapısı)","Puerta de las Bombas del Palacio (Tulumba Kapısı)"),
  r=[[[997,2191],[998,2179],[1025,2181],[1024,2192]]],tp=('g',24),
  b=U("Saray tulumbalarının bulunduğu bölüme açılan kapı. Tulumba, yangın söndürmekte kullanılan el pompasıdır. Konumu yaklaşıktır.",
      "The gate to the area of the palace pumps. A tulumba is a hand pump used to fight fires. Its position is approximate.",
      "La puerta que daba a la zona de las bombas del palacio. La tulumba es una bomba manual que se usaba contra los incendios. Su posición es aproximada.")),
 dict(id='src-selam-tasi',a=U("Selâm Taşı","Greeting Stone (Selâm Taşı)","Piedra del Saludo (Selâm Taşı)"),
  r=[[[733,1929],[733,1918],[745,1918],[744,1930]]],tp=('p',5),
  b=U("İkinci Avlu'da, Bâbüsselâm'dan açılan yolların başında işaretli taş.",
      "A stone marked in the Second Courtyard, where the paths from the Gate of Salutation begin.",
      "Una piedra señalada en el Segundo Patio, donde empiezan los caminos que parten de la Puerta del Saludo.")),
 dict(id='src-sarnic',a=U("Bizans Sarnıcı Kalıntısı","Byzantine Cistern Remains","Restos de la cisterna bizantina"),
  r=[[[837,1728],[838,1710],[847,1710],[846,1728]]],tp=('p',2.5),
  b=U("İkinci Avlu'nun zemininde görülen, Bizans dönemine ait sarnıcın üst kısmı.",
      "The top of a Byzantine cistern, visible in the ground of the Second Courtyard.",
      "La parte superior de una cisterna bizantina, visible en el suelo del Segundo Patio.")),
 dict(id='src-kuyu',a=U("Eski Kuyu","Old Well","Pozo antiguo"),
  r=[[[848,1675],[848,1664],[859,1665],[859,1676]]],tp=('p',4),
  b=U("İkinci Avlu'da, sarnıç kalıntısının yanındaki eski kuyu.",
      "An old well in the Second Courtyard, beside the cistern remains.",
      "Un pozo antiguo en el Segundo Patio, junto a los restos de la cisterna.")),
 dict(id='src-nisan-tasi',a=U("Nişan Taşı","Target Stone (Nişan Taşı)","Piedra de tiro (Nişan Taşı)"),
  r=[[[689,1353],[689,1342],[700,1342],[700,1354]]],tp=('p',9),
  b=U("İkinci Avlu'da, Bâbüssaâde'ye doğru işaretli nişan taşı.",
      "A target stone marked in the Second Courtyard, towards the Gate of Felicity.",
      "Una piedra de tiro señalada en el Segundo Patio, hacia la Puerta de la Felicidad.")),
 dict(id='src-sohum-aniti',a=U("Sohum Anıtı","Sukhum Monument (Sohum Anıtı)","Monumento de Sujumi (Sohum Anıtı)"),
  r=[[[837,1551],[838,1531],[850,1531],[849,1552]]],tp=('p',10),
  b=U("İkinci Avlu'da, planda Sohum Anıtı olarak işaretli anıt. Sohum, Karadeniz kıyısında bir liman kentidir.",
      "A monument in the Second Courtyard, marked on the plan as the Sukhum monument. Sukhum is a port town on the Black Sea coast.",
      "Un monumento en el Segundo Patio, señalado en el plano como monumento de Sujumi. Sujumi es una ciudad portuaria de la costa del Mar Negro.")),
 dict(id='src-arabalar-kapisi',a=U("Arabalar Kapısı","Carriage Gate (Arabalar Kapısı)","Puerta de los Carruajes (Arabalar Kapısı)"),
  r=[[[435,1628],[437,1604],[454,1605],[453,1629]]],tp=('g',26),
  b=U("İkinci Avlu'nun batı ucunda, Harem'e açılan kapı. Harem'in arabaları buradan geçerdi.",
      "The gate at the west end of the Second Courtyard that opens into the Harem. The Harem's carriages passed through it.",
      "La puerta del extremo oeste del Segundo Patio que da al Harén. Por ella pasaban los carruajes del Harén.")),
 dict(id='src-revaklar',a=U("Kitabeli Eski Revaklar","Arcades with Old Inscriptions","Arcadas con inscripciones antiguas"),
  r=[[[401,1976],[453,1629],[466,1630],[415,1977]]],tp=('r',22),
  b=U("İkinci Avlu'nun batı kenarında, eski kitabeler taşıyan revaklar.",
      "Arcades along the west edge of the Second Courtyard that carry old inscriptions.",
      "Arcadas del borde oeste del Segundo Patio que conservan inscripciones antiguas.")),
 dict(id='src-cenaze-ic',a=U("Cenaze Kapısı (iç kapı)","Death Gate, inner gate (Cenaze Kapısı)","Puerta de la Muerte, puerta interior (Cenaze Kapısı)"),
  r=[[[306,2064],[320,2064],[320,2088],[306,2088]]],tp=('g',24),
  b=U("Bir planda iki Cenaze Kapısı gösterilir: biri iç, biri dış kapı. Bu kayıt iç kapıdır; konumu yaklaşıktır.",
      "One plan shows two Death Gates, an inner one and an outer one. This entry is the inner gate; its position is approximate.",
      "Un plano muestra dos Puertas de la Muerte, una interior y otra exterior. Esta entrada es la puerta interior; su posición es aproximada.")),
 dict(id='src-yazicilar',a=U("Yazıcılar Odası","Scribes' Chamber","Sala de los escribas"),
  r=[[[532,1454],[578,1454],[578,1500],[532,1500]]],tp=('d',34),
  b=U("Kubbealtı'nın üç kubbeli biriminden biri; Divan kâtiplerinin (yazıcıların) odası.",
      "One of the three domed units of the Domed Chamber; the room of the Council's scribes.",
      "Una de las tres unidades abovedadas de la Sala de la Cúpula; la sala de los escribas del Consejo.")),
 # kitchens, legend 25..32 (west -> east) = our bays from the south end northwards
 dict(id='src-mutfak-25',kut=1,a=U("Padişah, Şehzade ve Valide Sultan Mutfakları","Kitchens of the Sultans, Princes and Valide Sultan","Cocinas de los sultanes, los príncipes y la valide sultana"),
  r=bay(9,10),tp=('m',30),b=U(MUT_TR+" Padişahın, şehzadelerin ve Valide Sultan'ın yemekleri burada hazırlanırdı.",MUT_EN+" The meals of the sultans, the princes and the Valide Sultan were prepared here.",MUT_ES+" Aquí se preparaban las comidas de los sultanes, los príncipes y la valide sultana.")),
 dict(id='src-mutfak-26',kut=1,a=U("Harem Kadınları Mutfağı","Harem Women's Kitchen","Cocina de las mujeres del Harén"),
  r=bay(8,8),tp=('m',30),b=U(MUT_TR+" Harem kadınlarının mutfağıdır.",MUT_EN+" The kitchen of the women of the Harem.",MUT_ES+" La cocina de las mujeres del Harén.")),
 dict(id='src-mutfak-27',kut=1,a=U("Nöbetçiler Mutfağı","Sentries' Kitchen","Cocina de los centinelas"),
  r=bay(7,7),tp=('m',30),b=U(MUT_TR+" Nöbetçi askerlerin mutfağıdır.",MUT_EN+" The kitchen of the sentries.",MUT_ES+" La cocina de los centinelas.")),
 dict(id='src-mutfak-28',kut=1,a=U("Divan Mutfağı","Divan Kitchen","Cocina del Diván"),
  r=bay(6,6),tp=('m',30),b=U(MUT_TR+" Divan toplantıları için yemek hazırlanan mutfaktır.",MUT_EN+" The kitchen that prepared meals for the Council sessions.",MUT_ES+" La cocina que preparaba las comidas de las sesiones del Consejo.")),
 dict(id='src-mutfak-29',kut=1,a=U("İç Oğlanlar (Page) Mutfağı","Pages' Kitchen","Cocina de los pajes"),
  r=bay(5,5),tp=('m',30),b=U(MUT_TR+" Enderun'daki iç oğlanların (page) mutfağıdır.",MUT_EN+" The kitchen of the pages of the Inner Palace.",MUT_ES+" La cocina de los pajes del Palacio Interior.")),
 dict(id='src-mutfak-30',kut=1,a=U("Hizmetliler Mutfağı","Servants' Kitchen","Cocina de los sirvientes"),
  r=bay(4,4),tp=('m',30),b=U(MUT_TR+" Saray hizmetlilerinin mutfağıdır.",MUT_EN+" The kitchen of the palace servants.",MUT_ES+" La cocina de los sirvientes del palacio.")),
 dict(id='src-mutfak-31',kut=1,a=U("Harem Hizmetindeki Kadınların Mutfağı","Kitchen of the Women Serving the Harem","Cocina de las mujeres al servicio del Harén"),
  r=bay(3,3),tp=('m',30),b=U(MUT_TR+" Harem'e hizmet eden kadınlar için ayrılmış mutfaktır.",MUT_EN+" The kitchen set aside for the women who served the Harem.",MUT_ES+" La cocina reservada a las mujeres que servían en el Harén.")),
 dict(id='src-mutfak-32',kut=1,a=U("Divan Memurları Mutfağı, Kahve ve Tatlı Odası","Divan Officials' Kitchen, Coffee and Pastry Room","Cocina de los funcionarios del Diván, sala de café y pastelería"),
  r=bay(1,2),tp=('m',30),b=U(MUT_TR+" Divan memurlarının mutfağı; kahve ve tatlı hazırlanan oda da buradadır.",MUT_EN+" The kitchen of the Divan officials, with the room where coffee and pastries were prepared.",MUT_ES+" La cocina de los funcionarios del Diván, con la sala donde se preparaban el café y la pastelería.")),
 dict(id='src-asci-yatakhane',a=U("Aşçı Çırakları ve Bulaşıkçı Koğuşu","Dormitory of the Apprentice Cooks and Dishwashers","Dormitorio de los aprendices de cocinero y los lavaplatos"),
  r=[[[1074,1654],[1074,1416],[1124,1416],[1124,1654]]],tp=('f',22),
  b=U("Mutfak sırasının İkinci Avlu'ya bakan yüzünde, aşçı çıraklarının ve bulaşıkçıların kaldığı koğuş.",
      "The dormitory of the apprentice cooks and dishwashers, on the side of the kitchen row that faces the Second Courtyard.",
      "El dormitorio de los aprendices de cocinero y los lavaplatos, en el lado de la hilera de cocinas que da al Segundo Patio.")),
 dict(id='src-kalayci',a=U("Kalaycıhane","Tin Foundry (Kalaycıhane)","Fundición de estaño (Kalaycıhane)"),
  r=[[[1074,1803],[1074,1662],[1124,1662],[1124,1803]]],tp=('f',18),
  b=U("Saray mutfaklarına bağlı kalay atölyesi; mutfak kapları için kalay burada işlenirdi.",
      "The tin workshop of the palace kitchens, where tin was worked for the cooking vessels.",
      "El taller de estaño de las cocinas del palacio, donde se trabajaba el estaño para los utensilios de cocina.")),
 dict(id='src-mutfak-alani',a=U("Mutfak Hizmetlilerinin Alanı","Area Used by the Kitchen Servants","Zona usada por los sirvientes de las cocinas"),
  r=[[[1030,1890],[1140,1890],[1140,2150],[1030,2150]]],tp=('p',1.2),
  b=U("Mutfak sırasının batı ucunda, mutfak hizmetlilerinin kullandığı açık alan.",
      "The open ground at the end of the kitchen row used by the kitchen servants.",
      "El terreno abierto, al final de la hilera de cocinas, que usaban los sirvientes de las cocinas.")),
]

# Notes appended to numbered entries (tr, en). Mirrors guncel.EK.
NOT={
 3:[("Başka bir planda saray tulumbaları (yangın pompaları) Birinci Avlu'nun bu kesiminde gösterilir.","Another plan marks the palace pumps (fire pumps) in this part of the First Courtyard.","Otro plano señala en esta parte del Primer Patio las bombas del palacio (bombas contra incendios).")],
 6:[("3B modelde mutfaklar tek tek ayrılmıştır: Padişah, Harem, nöbetçiler, Divan, iç oğlanlar, hizmetliler ve Harem hizmetindeki kadınların mutfakları ile Divan memurlarının mutfağı.","In the 3D model the kitchens are shown bay by bay: the kitchens of the Sultan, the Harem, the sentries, the Divan, the pages, the servants, the women serving the Harem, and the Divan officials.","En el modelo 3D las cocinas se muestran crujía por crujía: las de los sultanes, el Harén, los centinelas, el Diván, los pajes, los sirvientes, las mujeres al servicio del Harén y los funcionarios del Diván.")],
 24:[("Bir planda iki Cenaze Kapısı gösterilir, biri iç biri dış kapıdır.","One plan shows two Death Gates, an inner and an outer one.","Un plano muestra dos Puertas de la Muerte, una interior y otra exterior.")],
 25:[("Başka bir planda bu kenar boyunca uzanan yükseltilmiş şerit yalnızca teras olarak işaretlidir.","Another plan marks the raised strip along this side simply as a terrace.","Otro plano señala la franja elevada a lo largo de este lado simplemente como una terraza.")],
}

# Halberdiers: in the model plan numbers 14-19 are drawn as ONE barracks.
KISLA_AD=U("Zülüflü Baltacılar Kışlası","Halberdiers' Barracks (Zülüflü Baltacılar Kışlası)","Cuartel de los alabarderos de largos mechones (Zülüflü Baltacılar Kışlası)")
KISLA_GIRIS=U("Planda 14–19 numaralı yapılar tek bir kışla topluluğudur: ocak, koğuş, mescit, külhan, hamam ve dinlenme salonu.",
              "Plan numbers 14–19 together form one barracks complex: the quarters, dormitory, mosque, furnace, bath and staff room.",
              "Los números 14–19 del plano forman un único complejo de cuartel: los aposentos, el dormitorio, la mezquita, el horno, el baño y la sala de descanso.")

# footprints of 14-19 merged for the model: the union of 14, 16, 17, 18 and 19 (precomputed; the build has no shapely) plus the slanted dormitory 15.
# Walls follow this outline; the roofs are drawn on the original rectangles (see sayfa.py KISLA tavan).
KISLA_R=[[319, 1578], [328, 1578], [328, 1548], [354, 1548], [354, 1578], [362, 1578], [362, 1550], [412, 1550], [412, 1594], [405, 1594], [405, 1625], [280, 1625], [280, 1677], [242, 1677], [242, 1623], [254, 1623], [254, 1578], [260, 1578], [260, 1539], [319, 1539]]
KISLA_R2=[[283,1630],[423,1673],[412,1733],[273,1706]]
KISLA_M=[331,1633]
KISLA_H=22
