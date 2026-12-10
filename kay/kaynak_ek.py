# Extra objects for the 3D model that are NOT numbers of the Yedikıta plan (1-115).
# Source of the list and of the positions: the Topkapı Palace plan with legend (Wikimedia Commons "Topkapi Palace plan.svg", scan and legend
# by Gryffindor, vector by Gothika). Its numbering differs from ours, so these objects carry no number: they appear in the 3D model only
# (like the service building beside the Cooks' Mosque), not in the numbered index.
# Positions: that plan was registered on ours with a similarity transform (Gate of Salutation, Gate of Felicity, Divan, Outer Treasury,
# Beşir Ağa Mosque, kitchen row); small items in the Second Courtyard were shifted so that the cistern marker already in the model matches.
# Positions are therefore approximate (about +-10 m).
# Texts: only facts found in the sources of the Bibliography (TDV İslâm Ansiklopedisi, İstanbul Ansiklopedisi, Milli Saraylar, Büyük İstanbul Tarihi...).
# Items with no source beyond the plan legend keep one short sentence (under 300 characters, so no narration).
# Each item: id, names (tr, en, es), polygon(s) in plan coordinates, model type tp=(tip, height), bullets b (lists of sentences per language).

def U(tr, en, es): return dict(tr=tr, en=en, es=es)

# kitchen bays (our row of ten 58-unit bays, x 1152-1216, numbered 1..10 from the north) -> legend 25..32 (west to east)
def bay(a, b): return [[[1152, 1290 + 58 * (a - 1)], [1216, 1290 + 58 * (a - 1)], [1216, 1290 + 58 * b], [1152, 1290 + 58 * b]]]

K_TR = "Saray mutfaklarının (Matbah-ı Âmire) sıralı birimlerinden biri."
K_EN = "One of the bays of the palace kitchens (Matbah-ı Âmire)."
K_ES = "Una de las crujías de las cocinas del palacio (Matbah-ı Âmire)."

X = [
 dict(id='src-cellat', a=U("Cellât Çeşmesi", "Executioner's Fountain (Cellât Çeşmesi)", "Fuente del Verdugo (Cellât Çeşmesi)"),
  r=[[[844, 2306], [845, 2288], [858, 2289], [857, 2307]]], tp=('p', 12),
  b=U(["Birinci Avlu'da, Bâbüsselâm'a yaklaşırken sağ taraftaki duvarın önünde duran çeşme. Divan'ın verdiği idam cezaları bu çeşmenin önünde veya Divan Meydanı'nda infaz edilirdi; bu yüzden \"Siyaset Çeşmesi\" de denir.",
       "Cellâtlar infazdan sonra ellerini ve aletlerini burada yıkardı; çeşmenin adı da buradan gelir. Saray cellâtları, cellâtbaşının emrinde ayrı bir bölük oluştururdu ve Bostancı Ocağı'nın bir kolu sayılırdı."],
      ["A fountain in the First Courtyard, against the wall on the right as one approaches the Gate of Salutation. Death sentences ordered by the Imperial Council were carried out in front of this fountain or in the Council Square, which is why it is also called the Siyaset Çeşmesi, the fountain of capital punishment.",
       "After an execution the executioners washed their hands and their tools here, and this gave the fountain its name. The palace executioners formed a separate company under a chief executioner and were counted as a branch of the Bostancı corps."],
      ["Una fuente del Primer Patio, junto al muro de la derecha cuando uno se acerca a la Puerta del Saludo. Las condenas a muerte dictadas por el Consejo Imperial se ejecutaban delante de esta fuente o en la Plaza del Consejo, y por eso se la llama también Siyaset Çeşmesi, la fuente de la pena capital.",
       "Después de una ejecución, los verdugos se lavaban aquí las manos y sus instrumentos, y de ahí viene el nombre de la fuente. Los verdugos del palacio formaban una compañía aparte bajo un verdugo jefe y se contaban como una rama del cuerpo de los bostancı."])),
 dict(id='src-tulumba-kapisi', a=U("Tulumba Kapısı", "Gate to the Palace Pumps (Tulumba Kapısı)", "Puerta de las Bombas del Palacio (Tulumba Kapısı)"),
  r=[[[997, 2191], [998, 2179], [1025, 2181], [1024, 2192]]], tp=('g', 24),
  b=U(["Saray tulumbalarının bulunduğu bölüme açılan kapı. Tulumba, yangın söndürmekte kullanılan el pompasıdır. Konumu yaklaşıktır."],
      ["The gate to the area of the palace pumps. A tulumba is a hand pump used to fight fires. Its position is approximate."],
      ["La puerta que daba a la zona de las bombas del palacio. La tulumba es una bomba manual que se usaba contra los incendios. Su posición es aproximada."])),
 dict(id='src-selam-tasi', a=U("Selâm Taşı", "Greeting Stone (Selâm Taşı)", "Piedra del Saludo (Selâm Taşı)"),
  r=[[[733, 1929], [733, 1918], [745, 1918], [744, 1930]]], tp=('p', 5),
  b=U(["Divan Meydanı'nda, Divanhâne'ye giden yol boyunca protokole göre yerleştirilmiş hiza veya selâm taşlarından biri.",
       "Divan günlerinde devlet adamlarını Bâbüsselâm önünde kapıcıbaşı ve çavuşbaşı karşılar, yeniçeri ağası orada beklerdi. Vezirler rütbe sırasıyla selâmlaşır, gelen her vezir kendinden üsttekini bekler, sonra çavuşbaşı ve kapıcılar kethüdâsı eşliğinde divana yürürdü. Taşlar bu düzenin, yani kimin nerede durup kimi beklediğinin izidir; her birinin tam yeri kaynaklarda belirtilmez."],
      ["One of the alignment or greeting stones laid in the Council Square, by the rules of protocol, along the way to the Council Hall.",
       "On council days the chief gatekeeper and the chief usher received the statesmen in front of the Gate of Salutation, and the janissary agha waited there. The viziers greeted one another by rank, each new arrival waiting for the one above him, and then walked to the Council with the chief usher and the steward of the gatekeepers. The stones are a trace of this order, of who stood where and whom he waited for; the sources do not give the exact place of each one."],
      ["Una de las piedras de alineación o de saludo colocadas en la Plaza del Consejo, según las reglas del protocolo, en el camino hacia la Sala del Consejo.",
       "En los días del Consejo, el jefe de porteros y el jefe de ujieres recibían a los dignatarios delante de la Puerta del Saludo, y el agá de los jenízaros esperaba allí. Los visires se saludaban por rango, cada recién llegado esperaba al que estaba por encima de él y luego caminaban hacia el Consejo con el jefe de ujieres y el mayordomo de los porteros. Las piedras son la huella de este orden, de quién se ponía dónde y a quién esperaba; las fuentes no dan el lugar exacto de cada una."])),
 dict(id='src-kuyu', a=U("Eski Kuyu", "Old Well", "Pozo antiguo"),
  r=[[[848, 1675], [848, 1664], [859, 1665], [859, 1676]]], tp=('p', 4),
  b=U(["İkinci Avlu'da, sarnıç kalıntısının yanındaki eski kuyu."],
      ["An old well in the Second Courtyard, beside the cistern remains."],
      ["Un pozo antiguo en el Segundo Patio, junto a los restos de la cisterna."])),
 dict(id='src-nisan-tasi', a=U("Nişan Taşı", "Range Stone (Nişan Taşı)", "Piedra de alcance (Nişan Taşı)"),
  r=[[[689, 1353], [689, 1342], [700, 1342], [700, 1354]]], tp=('p', 9),
  b=U(["İkinci Avlu'da, III. Selim adına dikilmiş, 1790 tarihli bir nişan taşı vardır. Nişan taşı, okçulukta kırılan önemli bir rekorun unutulmaması için dikilen taştır; menzil taşları için de bu terim kullanılır.",
       "Menzil atışında atışın yapıldığı yere ayak taşı, okun en uzağa düştüğü yere ana taşı dikilirdi. Eski bir menzili aşmak isteyen okçu, bağlı olduğu tekkeden izin alırdı. İstanbul'da padişahlara, vezirlere ve ileri gelenlere ait pek çok nişan taşı vardır."],
      ["A range stone dated 1790, set up in the Second Courtyard in the name of Selim III. A nişan taşı is a stone put up so that an important record in archery is not forgotten, and the term is also used for range stones in general.",
       "In distance shooting a foot stone marked the place from which the shot was fired, and a main stone the place where the arrow fell farthest. An archer who wanted to beat an earlier mark needed the permission of his lodge. Istanbul has many such stones, set up for sultans, viziers and notables."],
      ["Una piedra de alcance fechada en 1790, erigida en el Segundo Patio en nombre de Selim III. Una nişan taşı es una piedra que se levanta para que no se olvide un récord importante de tiro con arco, y el término se usa también para las piedras de alcance en general.",
       "En el tiro a distancia, una piedra de pie marcaba el lugar desde el que se disparaba y una piedra principal el lugar donde la flecha había caído más lejos. El arquero que quería superar una marca anterior necesitaba el permiso de su cofradía. Estambul tiene muchas piedras de este tipo, levantadas para sultanes, visires y notables."])),
 dict(id='src-sohum-aniti', a=U("Sohum Kalesi Kitâbesi (Sohum Anıtı)", "Sukhum Fortress Inscription (Sukhum Monument)", "Inscripción de la fortaleza de Sujumi (monumento de Sujumi)"),
  r=[[[837, 1551], [838, 1531], [850, 1531], [849, 1552]]], tp=('p', 10),
  b=U(["İkinci Avlu'da duran kitâbe levhası, Karadeniz'in doğu kıyısındaki Sohum'da (bugünkü Abhazya) III. Ahmed döneminde yapılan kalenin inşasını anar.",
       "Levhada II. Abdülhamid'in tuğrası vardır. Sultan, 1877–78 Osmanlı-Rus Savaşı'nın sonunda kalenin elden çıkacağı anlaşılınca levhayı kaleden söktürmüştür. Levhanın avludaki yeri kaynaklarda farklı anlatılır; bu yüzden konumu yaklaşıktır."],
      ["An inscription panel in the Second Courtyard that commemorates the building of the fortress of Sukhum, on the eastern Black Sea coast in present-day Abkhazia, under Ahmed III.",
       "The panel carries the monogram (tuğra) of Abdülhamid II. At the end of the Russo-Turkish War of 1877–78, when it became clear that the fortress would be lost, the sultan had the panel removed from it. Sources place the panel in different spots in the courtyard, so its position here is approximate."],
      ["Una lápida con inscripción en el Segundo Patio que conmemora la construcción de la fortaleza de Sujumi, en la costa oriental del Mar Negro, en la actual Abjasia, bajo Ahmed III.",
       "La lápida lleva el monograma (tuğra) de Abdülhamid II. Al final de la guerra ruso-turca de 1877–78, cuando quedó claro que la fortaleza se perdería, el sultán hizo retirar la lápida de ella. Las fuentes sitúan la lápida en lugares distintos del patio, así que su posición aquí es aproximada."])),
 dict(id='src-arabalar-kapisi', a=U("Arabalar Kapısı", "Carriage Gate (Arabalar Kapısı)", "Puerta de los Carruajes (Arabalar Kapısı)"),
  r=[[[435, 1628], [437, 1604], [454, 1605], [453, 1629]]], tp=('g', 26),
  b=U(["Harem'in İkinci Avlu'ya açılan kapısı; Divanhâne'nin (Kubbealtı) arkasındadır. Üzerindeki 1586 tarihli kitâbe, Harem'in III. Murad döneminde genişletildiğini bildirir.",
       "Harem ağaları ve sultanın kadınları arabayla geldiklerinde bu kapıyı kullanırdı. Kızlar Kapısı da denir; anlatıldığına göre Harem kadınları sahil saraylarından dönerken, Valide Sultanlar ise oğulları tahta çıktıktan sonra Harem'e bu kapıdan girerdi.",
       "Kapıdan küçük, dikdörtgen bir odaya, oradan Kütahya çinileriyle kaplı Harem Ağaları Nöbet Yeri'ne geçilir. Bugün Harem'e bu kapıdan girilir."],
      ["The gate by which the Harem opens onto the Second Courtyard, behind the Council Hall (Kubbealtı). An inscription above it dated 1586 records that the Harem was enlarged under Murad III.",
       "The eunuchs and the sultan's women used this gate when they arrived by carriage. It is also called the Gate of Girls; it is said that the women of the Harem came in by it when they returned from the seaside palaces, and the Valide Sultans when they entered the Harem after their sons came to the throne.",
       "Through the gate one passes into a small rectangular room and then into the eunuchs' guardroom, covered with Kütahya tiles. Today the Harem is entered through this gate."],
      ["La puerta por la que el Harén se abre al Segundo Patio, detrás de la Sala del Consejo (Kubbealtı). Una inscripción fechada en 1586 sobre ella dice que el Harén se amplió bajo Murad III.",
       "Los eunucos y las mujeres del sultán usaban esta puerta cuando llegaban en carruaje. Se llama también Puerta de las Muchachas; se dice que las mujeres del Harén entraban por ella al volver de los palacios de la orilla, y las Valide Sultán cuando entraban en el Harén después de que sus hijos subieran al trono.",
       "Por la puerta se pasa a una pequeña sala rectangular y luego a la sala de guardia de los eunucos, revestida de azulejos de Kütahya. Hoy se entra en el Harén por esta puerta."])),
 dict(id='src-revaklar', a=U("Kitabeli Eski Revaklar", "Arcades with Old Inscriptions", "Arcadas con inscripciones antiguas"),
  r=[[[401, 1976], [453, 1629], [466, 1630], [415, 1977]]], tp=('r', 22),
  b=U(["İkinci Avlu'nun Haliç yönündeki, yani batı kenarındaki revak; Has Ahır avlusuna paralel uzanır ve on sekiz sütunludur. Kemerleri siyah-beyaz boyalı taştandır. Divanhâne'nin bittiği yerdeki ilk kemerin hizasında Harem girişi vardır ve bu bölümün çatısı diğerlerinden yüksektir.",
       "İkinci Avlu'nun kesintisiz mermer sütunlu revakları, Kanûnî'nin Divanhâne'yi, Adalet Kulesi'ni ve Dış Hazine'yi yeniden yaptırmasından sonra biçimlendi; bundan önce yalnızca iki ana kapının ve eski Divanhâne'nin önünde revak vardı. Revaklarda kitâbeler bulunur: örneğin Bâbüsselâm'ın üstünde bir ayet ve III. Mustafa onarım kitâbeleri."],
      ["The portico on the Golden Horn side, the west edge of the Second Courtyard, running parallel to the courtyard of the Royal Stables, with eighteen columns. Its arches are of black and white painted stone. The Harem entrance lies at the first arch after the end of the Council Hall, and the roof of this section is higher than the others.",
       "The unbroken marble-columned porticoes of the Second Courtyard took shape after Süleyman had the Council Hall, the Tower of Justice and the Outer Treasury rebuilt; before that only the two main gates and the old Council Hall had porticoes. The porticoes carry inscriptions, for example a verse above the Gate of Salutation and repair inscriptions of Mustafa III."],
      ["El pórtico del lado del Cuerno de Oro, el borde oeste del Segundo Patio, paralelo al patio de las Caballerizas Reales, con dieciocho columnas. Sus arcos son de piedra pintada de blanco y negro. La entrada al Harén está en el primer arco después del final de la Sala del Consejo, y el techo de esta parte es más alto que los demás.",
       "Los pórticos continuos de columnas de mármol del Segundo Patio tomaron forma después de que Solimán hiciera reconstruir la Sala del Consejo, la Torre de la Justicia y el Tesoro Exterior; antes solo había pórticos delante de las dos puertas principales y del antiguo Consejo. Los pórticos llevan inscripciones, por ejemplo un versículo sobre la Puerta del Saludo e inscripciones de reparación de Mustafa III."])),
 dict(id='src-cenaze-ic', a=U("Cenaze Kapısı (iç kapı)", "Funeral Gate, inner gate (Cenaze Kapısı)", "Puerta de los Funerales, puerta interior (Cenaze Kapısı)"),
  r=[[[306, 2064], [320, 2064], [320, 2088], [306, 2088]]], tp=('g', 24),
  b=U(["Bir planda Cenaze (Meyit) Kapısı iki kez gösterilir: biri iç, biri dış kapıdır. Kapı, İkinci Avlu'nun sol tarafında, Beşir Ağa Camii'nin yanında, Raht Hazinesi ile Baltacılar Koğuşu'nun sınırladığı köşededir. Adından, cenaze alaylarının saraydan çıktığı kapı olduğu anlaşılır. Bu kayıt iç kapıdır; konumu yaklaşıktır."],
      ["One plan shows the Funeral (Meyit) Gate twice, as an inner and an outer gate. The gate lies on the left side of the Second Courtyard, next to the Beşir Ağa Mosque, in the corner bounded by the Saddle Treasury and the Halberdiers' Quarters. Its name suggests that funeral processions left the palace by it. This entry is the inner gate; its position is approximate."],
      ["Un plano muestra dos veces la Puerta de los Funerales (Meyit), como puerta interior y como puerta exterior. La puerta está en el lado izquierdo del Segundo Patio, junto a la Mezquita de Beşir Ağa, en la esquina limitada por el Tesoro de las Sillas de Montar y el Cuartel de los Alabarderos. Su nombre sugiere que por ella salían del palacio los cortejos fúnebres. Esta entrada es la puerta interior; su posición es aproximada."])),
 dict(id='src-yazicilar', a=U("Yazıcılar Odası", "Scribes' Chamber", "Sala de los escribas"),
  r=[[[532, 1454], [578, 1454], [578, 1500], [532, 1500]]], tp=('d', 34),
  b=U(["Divanhâne üç kubbeli bölümden oluştuğu için Kubbealtı adını alır. Birinci kubbenin altı, divan toplantılarının yapıldığı ve padişahın toplantıyı kafesli pencereden izlediği odadır.",
       "Bitişikteki oda, divan kâtiplerinin (yazıcıların) bürosudur. Bir sonraki oda ise devletin idari ve mali kayıtlarının tutulduğu defterhânedir. Divan XVI. yüzyıldan itibaren haftada dört gün toplanırdı."],
      ["The Council Hall is called Kubbealtı, \"under the dome\", because it consists of three domed sections. The space under the first dome is the room where the Council met, with the lattice window from which the sultan followed the session.",
       "The adjacent room is the office of the Council's scribes. The next room is the records office (defterhane), where the administrative and financial records of the state were kept. From the sixteenth century the Council met four days a week."],
      ["La Sala del Consejo se llama Kubbealtı, \"bajo la cúpula\", porque consta de tres secciones abovedadas. El espacio bajo la primera cúpula es la sala donde se reunía el Consejo, con la ventana de celosía desde la que el sultán seguía la sesión.",
       "La sala contigua es la oficina de los escribas del Consejo. La siguiente es el archivo (defterhane), donde se guardaban los registros administrativos y financieros del Estado. Desde el siglo XVI el Consejo se reunía cuatro días a la semana."])),
 # kitchens, legend 25..32 (west -> east) = our bays from the south end northwards
 dict(id='src-mutfak-25', kut=1, a=U("Padişah, Şehzade ve Valide Sultan Mutfakları", "Kitchens of the Sultans, Princes and Valide Sultan", "Cocinas de los sultanes, los príncipes y la valide sultana"),
  r=bay(9, 10), tp=('m', 30),
  b=U([K_TR + " Padişahın yemekleri matbah-ı hasın \"kuşhâne\" bölümünde, en iyi malzeme ve en usta aşçılarla pişirilirdi. Mutfak kayıtları, haseki sultan ile odalıkların da bu mutfaktan yemek aldığını gösterir.",
       "Valide Sultan mutfağı dış ve iç olmak üzere iki bölümden oluşurdu ve padişahın kızlarına, yeğenlerine ve eşlerine de yemek çıkarırdı. Matbah-ı Âmire'nin sırası on birimden oluşur; her birimin bir pişirme salonu ve ince, uzun bir bacası vardır. Günde birkaç bin kişiye, törenlerde çok daha fazlasına yemek çıkarılırdı."],
      [K_EN + " The sultan's meals were cooked in the kuşhane section of the sultan's kitchen (matbah-ı has), with the best ingredients and the most skilled cooks. The kitchen records show that the sultan's consort and the odalisques also took their meals from this kitchen.",
       "The Valide Sultan's kitchen had an outer and an inner part and also fed the sultan's daughters, nieces and wives. The row of the palace kitchens consists of ten units, each with a cooking hall and a tall, narrow chimney. Several thousand people were fed on an ordinary day, and many more at ceremonies."],
      [K_ES + " Las comidas del sultán se cocinaban en la sección kuşhane de la cocina del sultán (matbah-ı has), con los mejores ingredientes y los cocineros más hábiles. Los registros de las cocinas muestran que la consorte del sultán y las odaliscas tomaban también sus comidas de esta cocina.",
       "La cocina de la Valide Sultán tenía una parte exterior y otra interior, y alimentaba también a las hijas, las sobrinas y las esposas del sultán. La hilera de las cocinas del palacio consta de diez unidades, cada una con una sala de cocción y una chimenea alta y estrecha. En un día normal se daba de comer a varios miles de personas, y a muchas más en las ceremonias."])),
 dict(id='src-mutfak-26', kut=1, a=U("Harem Kadınları Mutfağı", "Harem Women's Kitchen", "Cocina de las mujeres del Harén"),
  r=bay(8, 8), tp=('m', 30),
  b=U([K_TR + " Sultanlar dışında Harem'deki kadınların yemeklerini hazırlayan mutfaktır."],
      [K_EN + " It prepared the meals of the women of the Harem, apart from the sultans."],
      [K_ES + " Preparaba las comidas de las mujeres del Harén, aparte de los sultanes."])),
 dict(id='src-mutfak-27', kut=1, a=U("Nöbetçiler Mutfağı", "Sentries' Kitchen", "Cocina de los centinelas"),
  r=bay(7, 7), tp=('m', 30),
  b=U([K_TR + " Plan, burayı nöbetçi görevlilerin mutfağı olarak gösterir."],
      [K_EN + " The plan marks it as the kitchen of the sentries."],
      [K_ES + " El plano la señala como la cocina de los centinelas."])),
 dict(id='src-mutfak-28', kut=1, a=U("Divan Mutfağı", "Divan Kitchen", "Cocina del Diván"),
  r=bay(6, 6), tp=('m', 30),
  b=U([K_TR + " Divan üyelerine ve Bâbüssaâde ağasına yemek çıkaran misafir mutfağı da sarayın yemek birimleri arasındaydı."],
      [K_EN + " The guest kitchen, which fed the members of the Council and the Chief White Eunuch, was also among the cooking units of the palace."],
      [K_ES + " La cocina de invitados, que alimentaba a los miembros del Consejo y al jefe de los eunucos blancos, estaba también entre las unidades de cocina del palacio."])),
 dict(id='src-mutfak-29', kut=1, a=U("İç Oğlanlar (Page) Mutfağı", "Pages' Kitchen", "Cocina de los pajes"),
  r=bay(5, 5), tp=('m', 30),
  b=U([K_TR + " Enderun Mektebi'ndeki genç iç oğlanlarının yemeklerini hazırlayan mutfaktır."],
      [K_EN + " It prepared the meals of the young pages of the Enderun School."],
      [K_ES + " Preparaba las comidas de los jóvenes pajes de la Escuela del Enderun."])),
 dict(id='src-mutfak-30', kut=1, a=U("Hizmetliler Mutfağı", "Servants' Kitchen", "Cocina de los sirvientes"),
  r=bay(4, 4), tp=('m', 30),
  b=U([K_TR + " Plan, burayı saray hizmetlilerinin mutfağı olarak gösterir."],
      [K_EN + " The plan marks it as the kitchen of the palace servants."],
      [K_ES + " El plano la señala como la cocina de los sirvientes del palacio."])),
 dict(id='src-mutfak-31', kut=1, a=U("Harem Hizmetindeki Kadınların Mutfağı", "Kitchen of the Women Serving the Harem", "Cocina de las mujeres al servicio del Harén"),
  r=bay(3, 3), tp=('m', 30),
  b=U([K_TR + " Plan, burayı Harem'e hizmet eden kadınlar için ayrılmış mutfak olarak gösterir."],
      [K_EN + " The plan marks it as the kitchen set aside for the women who served the Harem."],
      [K_ES + " El plano la señala como la cocina reservada a las mujeres que servían en el Harén."])),
 dict(id='src-mutfak-32', kut=1, a=U("Divan Memurları Mutfağı, Kahve ve Tatlı Odası", "Divan Officials' Kitchen, Coffee and Pastry Room", "Cocina de los funcionarios del Diván, sala de café y pastelería"),
  r=bay(1, 2), tp=('m', 30),
  b=U([K_TR + " Plan, burayı divan memurlarının mutfağı ve kahve ile tatlı hazırlanan oda olarak gösterir. Mutfak sırası genellikle on birim olarak anlatılır; bunlardan ikisi helvahâneye (tatlı, reçel ve şerbet atölyesi) aittir."],
      [K_EN + " The plan marks it as the kitchen of the Divan officials and the room where coffee and pastries were prepared. The kitchen row is usually described as ten units, two of which belonged to the Helvahane, the workshop for sweets, jams and syrups."],
      [K_ES + " El plano la señala como la cocina de los funcionarios del Diván y la sala donde se preparaban el café y los dulces. La hilera de cocinas se describe por lo general como diez unidades, dos de las cuales pertenecían a la Helvahane, el taller de dulces, mermeladas y jarabes."])),
 dict(id='src-asci-yatakhane', a=U("Aşçı Çırakları ve Bulaşıkçı Koğuşu", "Dormitory of the Apprentice Cooks and Dishwashers", "Dormitorio de los aprendices de cocinero y los lavaplatos"),
  r=[[[1074, 1654], [1074, 1416], [1124, 1416], [1124, 1654]]], tp=('f', 22),
  b=U(["Mutfak personelinin kaldığı koğuşlar mutfakların karşısındaydı ve sonradan yıkıldı. 1500 dolayında ikinci mutfakta yaklaşık 160 aşçı, fırıncı ve hizmetli çalışırdı. Yağhane yakınında ahşap bir aşçılar mescidi de vardı. Bu kaydın konumu yaklaşıktır."],
      ["The wards of the kitchen staff stood opposite the kitchens and were later demolished. Around 1500 the second kitchen had about 160 cooks, bakers and servants. A wooden cooks' mosque also stood near the Yağhane. The position of this entry is approximate."],
      ["Los dormitorios del personal de las cocinas estaban frente a las cocinas y fueron demolidos más tarde. Hacia 1500, la segunda cocina tenía unos 160 cocineros, panaderos y sirvientes. Cerca de la Yağhane había también una mezquita de madera de los cocineros. La posición de esta entrada es aproximada."])),
 dict(id='src-kalayci', a=U("Kalaycıhane", "Tin Foundry (Kalaycıhane)", "Fundición de estaño (Kalaycıhane)"),
  r=[[[1074, 1803], [1074, 1662], [1124, 1662], [1124, 1803]]], tp=('f', 18),
  b=U(["Mutfakların kalay atölyesi. Bakır kaplar kalaylanırdı; kalaycılar, mutfaklara bağlı hizmet gruplarından biriydi."],
      ["The tinning workshop of the kitchens. Copper vessels were tinned, and the tinsmiths were one of the service groups attached to the kitchens."],
      ["El taller de estañado de las cocinas. Los recipientes de cobre se estañaban, y los estañadores eran uno de los grupos de servicio vinculados a las cocinas."])),
 dict(id='src-mutfak-alani', a=U("Mutfak Hizmetlilerinin Alanı", "Area Used by the Kitchen Servants", "Zona usada por los sirvientes de las cocinas"),
  r=[[[1030, 1890], [1140, 1890], [1140, 2150], [1030, 2150]]], tp=('p', 1.2),
  b=U(["Mutfak sırasının yanında, mutfak hizmetlilerinin kullandığı açık alan."],
      ["The open ground beside the kitchen row used by the kitchen servants."],
      ["El terreno abierto junto a la hilera de cocinas que usaban los sirvientes de las cocinas."])),
 dict(id='src-gozdeler-tasligi', a=U("Gözdeler Taşlığı (Mabeyn Taşlığı)", "Courtyard of the Favourites (Mabeyn Courtyard)", "Patio de las Favoritas (Patio del Mabeyn)"),
  r=[[[452, 740], [552, 740], [552, 908], [452, 908]]], tp=('p', 1.2),
  b=U(["Büyük Havuz'a bakan, Çifte Kasırlar'ın yanındaki açık avlu. Aslında bahçenin üstünde yükseltilmiş bir teras gibidir; kenarından aşağıdaki geniş havuza ve ötesine bakılır.",
       "Ön tarafı açıktır, çevresini yapılar kuşatır. XVI. ve XVII. yüzyıllarda kenarları pek doldurulmamış, gözetim altında yaşayan şehzadelere ayrılmıştı; revakların üstündeki küçük pencereler onların odalarına aittir.",
       "I. Abdülhamid (1774–1789) Altın Yol'un üzerine Gözdeler Dairesi'ni yaptırınca avlu kadınlara da açıldı; adını burada kalan gözdelerden alır. Avlunun doğusunda ayrıca Mabeyn Yolu uzanır."],
      ["The open courtyard beside the Twin Pavilions, facing the Great Pool. It is really a raised terrace above the garden; from its edge you look down on the large pool and the view beyond.",
       "It is open on one side and ringed by buildings. In the 16th and 17th centuries its sides were left mostly empty and kept for the princes, who lived under watch; the small windows above the porticoes belong to their rooms.",
       "After Abdulhamid I (r. 1774–1789) built the Favourites' Apartments above the Golden Way, the courtyard was opened to the women as well, and it takes its name from the favourites who stayed there. To its east runs the Mabeyn Road."],
      ["El patio abierto junto a los Pabellones Gemelos, frente al Gran Estanque. En realidad es una terraza elevada sobre el jardín; desde su borde se mira abajo hacia el gran estanque y el paisaje más allá.",
       "Está abierto por un lado y rodeado de edificios. En los siglos XVI y XVII sus lados se dejaron casi vacíos y se reservaron a los príncipes, que vivían vigilados; las pequeñas ventanas sobre los pórticos pertenecen a sus habitaciones.",
       "Cuando Abdülhamid I (r. 1774–1789) construyó los Apartamentos de las Favoritas sobre el Camino Dorado, el patio se abrió también a las mujeres, y recibe su nombre de las favoritas que se alojaban allí. Al este corre el Camino del Mabeyn."])),
 dict(id='src-mabeyn-yolu', a=U("Mabeyn Yolu Çini Sanat Galerisi", "Tile Gallery on the Mabeyn Road", "Galería de azulejos del Camino del Mabeyn"),
  r=[[[556, 731], [570, 731], [570, 905], [556, 905]]], tp=('f', 14),
  b=U(["Eskiden padişahın kabul salonu olan Mabeyn ile Harem'i birbirine bağlayan tarihî bir geçit. Yalnızca padişahın özel kullanımına ayrılmıştı ve uzun süre kapalı kaldı.",
       "Bugün bu koridorda sarayın kendi depolarındaki çini parçalarından oluşan bir galeri bulunur; parçaların eşleştirilip birleştirilmesi çalışması sürmektedir."],
      ["A historic passage that once joined the Mabeyn, the sultan's reception hall, to the Harem. It was kept for the sultan's private use and stayed closed for a long time.",
       "Today the corridor holds a gallery of tile pieces from the palace's own stores; the work of matching and joining the fragments is still going on."],
      ["Un pasaje histórico que unía el Mabeyn, la sala de recepción del sultán, con el Harén. Estaba reservado al uso privado del sultán y permaneció cerrado durante mucho tiempo.",
       "Hoy el corredor alberga una galería de piezas de azulejo de los propios almacenes del palacio; el trabajo de emparejar y unir los fragmentos continúa."])),
 dict(id='src-gozdeler-dairesi', a=U("Gözdeler Dairesi (Mabeyn Yolu üst katları)", "Favourites' Apartments (upper floors above the Mabeyn Road)", "Apartamentos de las Favoritas (pisos altos sobre el Camino del Mabeyn)"),
  r=[[[556, 731], [570, 731], [570, 905], [556, 905]]], tp=('f', 36),
  b=U(["I. Abdülhamid döneminde (1774–1789) Altın Yol'un ve Mabeyn yolundaki galerinin üst katlarına yapılan dairedir; padişahın gözdeleri burada kalırdı.",
       "Yapı galerinin üstündedir; yüzü Gözdeler Taşlığı'na bakar. Alt kattaki koridordan ve I. Abdülhamid'in Mabeyn Dairesi'nden gizli bir merdivenle çıkılırdı.",
       "Modelde galeri alt kat, daire ise onun üstündeki iki kat olarak ayrı gösterilir."],
      ["The apartment was built in the time of Abdulhamid I (1774–1789) on the upper floors above the Golden Way and the gallery on the Mabeyn Road; the sultan's favourites lived here.",
       "The building stands above the gallery and faces the Courtyard of the Favourites. It was reached from the corridor below and by a secret staircase from Abdulhamid I's Mabeyn Apartment.",
       "In the model the gallery is the ground floor and the apartment is shown separately as the two floors above it."],
      ["El apartamento se construyó en tiempos de Abdülhamid I (1774–1789) en los pisos altos sobre el Camino Dorado y la galería del Camino del Mabeyn; aquí vivían las favoritas del sultán.",
       "El edificio se alza sobre la galería y da al Patio de las Favoritas. Se llegaba desde el corredor de abajo y por una escalera secreta desde el Apartamento del Mabeyn de Abdülhamid I.",
       "En el modelo la galería es la planta baja y el apartamento se muestra aparte, como los dos pisos que hay encima."])),
 # Outside the palace, below its walls (owner's request 2026-12-10): both stand in Gülhane Park. Positions follow the satellite fit
 # already used for the shore, the park trees and the column (IM in model.tpl.html); approximate.
 dict(id='src-gotlar-sutunu', a=U("Gotlar Sütunu", "Column of the Goths (Gotlar Sütunu)", "Columna de los Godos (Gotlar Sütunu)"),
  r=[[[682, -81], [712, -81], [712, -51], [682, -51]]], tp=('p', 100),
  b=U(["Gülhane Parkı'nda, saray surlarının aşağısında ve Sarayburnu'na yakın duran mermer bir Roma zafer sütunu. Yüksekliği 18,5 metre kadardır ve şehirde Roma döneminden kalan en eski anıtlardan biridir.",
       "Gotlara karşı kazanılan bir zaferin anısına 3. ya da 4. yüzyılda dikilmiştir. Zaferin büyük olasılıkla II. Claudius Gothicus'a ya da Büyük Konstantin'e ait olduğu kabul edilir; kesin tarihi bilinmez. Kaidesindeki Latince yazıt \"Fortunae reduci ob devictos Gothos\", yani \"Gotları yendiği için geri dönen Talih'e\" der.",
       "Sütun Marmara Adası mermerindendir ve tepesinde Korint başlığı vardır. Başlığın üstünde bir zamanlar bir heykel durduğu, bunun Talih tanrıçası Tykhe'nin ya da Bizans'ın efsanevi kurucusu Byzas'ın heykeli olabileceği anlatılır; heykel günümüze ulaşmamıştır. Osmanlı döneminde sütun, sarayın dış bahçelerinin içinde kalıyordu."],
      ["A Roman victory column of marble in Gülhane Park, below the palace walls and close to Seraglio Point. It is about 18.5 metres high and is one of the oldest monuments of the Roman period in the city.",
       "It was set up in the 3rd or 4th century to celebrate a victory over the Goths. The victory is usually given to Claudius II Gothicus or to Constantine the Great; the exact date is not known. The Latin inscription on its base reads \"Fortunae reduci ob devictos Gothos\", \"To Fortune who returns, for the defeat of the Goths\".",
       "The column is of marble from the island of Marmara and is crowned with a Corinthian capital. A statue once stood on top, said to be of Fortune (Tyche) or of Byzas, the legendary founder of Byzantium; it has not survived. In Ottoman times the column stood inside the outer gardens of the palace."],
      ["Una columna romana de la victoria, de mármol, en el parque de Gülhane, bajo las murallas del palacio y cerca de la punta del Serrallo. Mide unos 18,5 metros y es uno de los monumentos más antiguos de época romana de la ciudad.",
       "Se levantó en el siglo III o IV para celebrar una victoria sobre los godos. La victoria suele atribuirse a Claudio II el Gótico o a Constantino el Grande; no se conoce la fecha exacta. La inscripción latina de su base dice \"Fortunae reduci ob devictos Gothos\", \"A la Fortuna que regresa, por la derrota de los godos\".",
       "La columna es de mármol de la isla de Mármara y la corona un capitel corintio. En lo alto hubo una estatua, que se dice que era de la Fortuna (Tique) o de Bizas, el legendario fundador de Bizancio; no se ha conservado. En época otomana, la columna quedaba dentro de los jardines exteriores del palacio."])),
 dict(id='src-gulhane-parki', a=U("Gülhane Parkı", "Gülhane Park", "Parque de Gülhane"),
  r=[[[-1152, 1216], [-796, 874], [-440, 532], [-100, 490], [-83, 916], [-7, 1383], [-94, 1685], [-212, 1932], [-524, 1959], [-876, 1717]],
     [[-56, 175], [69, -257], [143, -516], [437, -642], [669, -552], [835, -317], [902, -63], [649, -8], [440, -8], [300, -12], [185, -10], [140, 170]]],
  tp=('p', 1),
  b=U(["Saray surlarının aşağısında, Birinci Avlu'nun yanından Sarayburnu'na kadar uzanan ağaçlık yamaç, sarayın dış bahçesiydi. II. Mehmed'in yaptırdığı dış surun (Sur-ı Sultani) içinde kalan bu alanda korular, bostanlar ve meyve bahçeleri vardı. Bahçelere, aynı zamanda muhafızlık da yapan saray bahçıvanları, yani Bostancılar bakardı.",
       "Gülhane, yani \"gül evi\" adı bahçelerdeki bir yapıdan gelir. 3 Kasım 1839'da burada, devlet adamları, yabancı elçiler ve halk önünde Gülhane Hatt-ı Hümayunu okundu. Sultan Abdülmecid adına Mustafa Reşid Paşa'nın okuduğu bu fermanla Tanzimat dönemi başladı.",
       "Saray 1856'da Dolmabahçe'ye taşındıktan sonra dış bahçelerin bir bölümü şehrin parkı olarak düzenlendi ve 1912'de halka açıldı. Gotlar Sütunu parkın kuzey ucunda durur. Padişahların alayları seyrettiği Alay Köşkü ise parkın güney köşesinde, dış surun üzerindedir."],
      ["The wooded slope below the palace walls, from beside the First Courtyard down to Seraglio Point, was the palace's outer garden. It lay inside the outer wall built by Mehmed II (Sur-ı Sultani) and held groves, vegetable gardens and orchards. They were tended by the palace gardeners (bostancı), who also served as guards.",
       "The name Gülhane, \"house of roses\", comes from a building in the gardens. Here, on 3 November 1839, the Gülhane Edict was read out before statesmen, foreign envoys and a crowd. Read by Mustafa Reshid Pasha in the name of Sultan Abdülmecid, it opened the reform period known as the Tanzimat.",
       "After the court moved to Dolmabahçe Palace in 1856, part of the outer gardens was laid out as a city park and opened to the public in 1912. The Column of the Goths stands at its northern end. The Procession Pavilion (Alay Köşkü), from which sultans watched processions, sits on the outer wall at the park's southern corner."],
      ["La ladera arbolada bajo las murallas del palacio, desde el Primer Patio hasta la punta del Serrallo, era el jardín exterior del palacio. Quedaba dentro de la muralla exterior construida por Mehmed II (Sur-ı Sultani) y tenía arboledas, huertas y frutales. La cuidaban los jardineros del palacio (bostancı), que también servían de guardias.",
       "El nombre Gülhane, \"casa de las rosas\", viene de un edificio de los jardines. Aquí, el 3 de noviembre de 1839, se leyó el Edicto de Gülhane ante los dignatarios, los embajadores extranjeros y el pueblo. Leído por Mustafa Reşid Pachá en nombre del sultán Abdülmecid, abrió el periodo de reformas conocido como Tanzimat.",
       "Después de que la corte se trasladara al palacio de Dolmabahçe en 1856, una parte de los jardines exteriores se convirtió en parque de la ciudad y se abrió al público en 1912. La Columna de los Godos se alza en su extremo norte. El Pabellón de los Desfiles (Alay Köşkü), desde el que los sultanes veían los desfiles, está sobre la muralla exterior, en la esquina sur del parque."])),
]

# Notes appended to numbered entries (tr, en, es). Merged into the texts by sayfa.py (Spanish through guncel.ES).
NOT = {
 3: [("Başka bir planda saray tulumbaları (yangın pompaları) Birinci Avlu'nun bu kesiminde gösterilir.", "Another plan marks the palace pumps (fire pumps) in this part of the First Courtyard.", "Otro plano señala en esta parte del Primer Patio las bombas del palacio (bombas contra incendios).")],
 6: [("3B modelde mutfaklar tek tek ayrılmıştır: Padişah, Harem, nöbetçiler, Divan, iç oğlanlar, hizmetliler ve Harem hizmetindeki kadınların mutfakları ile Divan memurlarının mutfağı.", "In the 3D model the kitchens are shown bay by bay: the kitchens of the Sultan, the Harem, the sentries, the Divan, the pages, the servants, the women serving the Harem, and the Divan officials.", "En el modelo 3D las cocinas se muestran crujía por crujía: las de los sultanes, el Harén, los centinelas, el Diván, los pajes, los sirvientes, las mujeres al servicio del Harén y los funcionarios del Diván.")],
 24: [("Bir planda iki Cenaze Kapısı gösterilir, biri iç biri dış kapıdır.", "One plan shows two Funeral Gates, an inner and an outer one.", "Un plano muestra dos Puertas de los Funerales, una interior y otra exterior.")],
 25: [("Başka bir planda bu kenar boyunca uzanan yükseltilmiş şerit yalnızca teras olarak işaretlidir.", "Another plan marks the raised strip along this side simply as a terrace.", "Otro plano señala la franja elevada a lo largo de este lado simplemente como una terraza.")],
}

def _n(n, tr, en, es): NOT.setdefault(n, []).append((tr, en, es))
_n(73, "Saray mutfaklarından gelen yemekler Harem'in bu bölümünde, bu koridor boyunca dağıtılırdı.",
 "Meals coming from the palace kitchens were handed out in this part of the Harem, along this corridor.",
 "Las comidas que llegaban de las cocinas del palacio se repartían en esta parte del Harén, a lo largo de este corredor.")
_n(92, "Valide Sultan Hamamı güneyde durur; kuzeyinde, ayrı bir yapı olarak Hünkâr Hamamı yer alır.",
 "The Valide Sultan's Bath stands at the south end; to its north, as a separate building, is the Sultan's Bath.",
 "El Baño de la Valide Sultán está al sur; al norte, como edificio aparte, se encuentra el Baño del Sultán.")
_n(93, "Hünkâr Hamamı kuzeyde, Valide Sultan Hamamı güneyde durur; ikisi yan yana duran ayrı yapılardır.",
 "The Sultan's Bath stands to the north and the Valide Sultan's Bath to the south: two separate buildings side by side.",
 "El Baño del Sultán queda al norte y el de la Valide Sultán al sur: dos edificios distintos, uno junto a otro.")
_n(8, "Üçüncü Avlu padişahın özel alanı olduğundan kapıda ak ağalar nöbet tutardı; izinsiz kimse geçemezdi.",
 "Because the Third Courtyard was the sultan's private realm, white eunuchs (the ak ağalar) stood guard at the gate, and nobody passed without leave.",
 "Como el Tercer Patio era el ámbito privado del sultán, los eunucos blancos (los ak ağalar) montaban guardia en la puerta y nadie pasaba sin permiso.")
_n(8, "Önündeki geniş saçaklı revak, törenlerde padişahın tahta oturduğu yerdir.",
 "The broad-eaved portico in front is where the sultan sat on his throne during ceremonies.",
 "El amplio pórtico de aleros anchos que tiene delante es donde el sultán se sentaba en su trono durante las ceremonias.")
_n(8, "Revağın ağaçlara bakan tarafındaki bir sütunun altında, bu kapının önünde yapılan bir töreni gösteren 1789 tarihli bir minyatür panosu vardır; törenlerin nasıl düzenlendiğini anlamak için çok işe yarar.",
 "Under a column on the tree side of the portico is a panel dated 1789 with a miniature-style picture of a ceremony at this gate; it helps to understand how the ceremonies were arranged.",
 "Bajo una columna del lado de los árboles del pórtico hay un panel fechado en 1789 con una imagen, al estilo de una miniatura, de una ceremonia ante esta puerta; ayuda a entender cómo se organizaban las ceremonias.")
_n(8, "Kutsal Emanetler arasında saklanan Sancak-ı Şerif, büyük bir sefere çıkılırken Üçüncü Avlu'dan bu kapıdan geçirilip törenle dışarı çıkarılırdı.",
 "The Holy Banner (Sancak-ı Şerif), kept with the sacred relics, was carried out of the Third Courtyard through this gate in a ceremony when the army set out on a great campaign.",
 "La Santa Bandera (Sancak-ı Şerif), guardada con las reliquias sagradas, se sacaba del Tercer Patio por esta puerta en una ceremonia cuando el ejército partía a una gran campaña.")
_n(47, "Adı, padişaha sunulan rapor ve dilekçe anlamına gelen «arz»dan gelir: Divan günlerinde sadrazam ve vezirler kurulun kararlarını burada padişaha sunardı.",
 "Its name comes from arz, a report or petition presented to the sultan: on council days the grand vizier and the other viziers brought the Council's decisions here.",
 "Su nombre viene de arz, el informe o petición que se presentaba al sultán: los días del Consejo, el gran visir y los demás visires traían aquí las decisiones del Consejo.")
_n(47, "Padişah, üstü kubbeli tahtında oturur, huzura çıkanlar ayakta ve sessizce beklerdi.",
 "The sultan sat on his canopied throne while those admitted to his presence stood and waited in silence.",
 "El sultán se sentaba en su trono con dosel mientras quienes eran admitidos ante él esperaban de pie y en silencio.")
_n(47, "Yapıyı çevreleyen, mermer sütunlarla taşınan geniş saçaklı revak onu dışarıdan bir köşk gibi gösterir.",
 "The broad-eaved portico on marble columns around the building makes it look from outside like a pavilion.",
 "El amplio pórtico de aleros anchos sobre columnas de mármol que rodea el edificio le da, desde fuera, aspecto de pabellón.")
_n(33, "Bugün yapı İç Hazine (Enderun Hazinesi) adıyla bilinir.",
 "Today the building is known as the Inner Treasury (Enderun Treasury).",
 "Hoy el edificio se conoce como el Tesoro Interior (Tesoro del Enderun).")
_n(40, "Kutsal Emanetler Sergisi Üçüncü Avlu'nun batı tarafındadır.",
 "The Sacred Relics exhibition lies on the west side of the Third Courtyard.",
 "La exposición de las Sagradas Reliquias está en el lado oeste del Tercer Patio.")
_n(49, "İçeride I. Ahmed'in törenlerde kullanılan tahtı bulunur.",
 "Inside is the throne of Ahmed I, which was used at ceremonies.",
 "En el interior está el trono de Ahmed I, que se usaba en las ceremonias.")
_n(57, "Köşkün kuzeydoğu dış tarafında şehre ve Boğaz'a bakan bir seyir yeri vardır.",
 "Outside the north-eastern side of the pavilion there is a viewing place with a view of the city and the Bosphorus.",
 "En el exterior del lado nordeste del pabellón hay un mirador con vistas a la ciudad y al Bósforo.")
_n(53, "Köşk her zaman açık değildir; girişi merdivenlerden çıkınca yukarıdadır.",
 "The pavilion is not always open; its entrance is at the top of the stairs.",
 "El pabellón no siempre está abierto; su entrada está en lo alto de las escaleras.")
_n(52, "Köşkün batı tarafında Süleymaniye Camii görülür.",
 "To the west of the pavilion the Süleymaniye Mosque can be seen.",
 "Al oeste del pabellón se ve la Mezquita de Solimán (Süleymaniye).")
_n(52, "Süleymaniye, Mimar Sinan'ın Kanûnî Sultan Süleyman için yaptığı külliyedir; 1557'de tamamlandı. Şehrin üçüncü tepesinde yükselir; büyük kubbesi ve dört minaresiyle İstanbul'un en büyük Osmanlı külliyelerinden biridir. Bahçesindeki türbelerde Kanûnî ile Hürrem (Roxelana) yatar.",
 "The Süleymaniye is the complex that the architect Sinan built for Suleiman the Magnificent; it was completed in 1557. It stands on the third hill of the city and, with its great dome and four minarets, is one of the largest Ottoman complexes in Istanbul. In the tombs in its garden lie Suleiman and Hürrem (Roxelana).",
 "La Süleymaniye es el complejo que el arquitecto Sinan construyó para Solimán el Magnífico; se terminó en 1557. Se alza sobre la tercera colina de la ciudad y, con su gran cúpula y sus cuatro alminares, es uno de los mayores conjuntos otomanos de Estambul. En los mausoleos de su jardín reposan Solimán y Hürrem (Roxelana).")
_n(5, "Bugün bu yapı ziyaretçiler için tuvalet olarak kullanılır.",
 "Today this building is used as toilets for visitors.",
 "Hoy este edificio se usa como aseos para los visitantes.")
_n(6, "Mutfak bölümünde bugün bir kafeterya bulunur.",
 "Today there is a cafeteria in the kitchen area.",
 "Hoy hay una cafetería en la zona de las cocinas.")
_n(11, "Yazıcılar Odası (divan kâtiplerinin bürosu) aynı yapının içindedir; ayrı bir yapı değildir.",
 "The Scribes' Chamber, the office of the Council's clerks, is inside this same building; it is not a separate structure.",
 "La Sala de los escribas, la oficina de los secretarios del Consejo, está dentro de este mismo edificio; no es una construcción aparte.")

# Halberdiers: in the model plan numbers 14-19 are drawn as ONE barracks.
KISLA_AD = U("Zülüflü Baltacılar Kışlası", "Halberdiers' Barracks (Zülüflü Baltacılar Kışlası)", "Cuartel de los alabarderos de largos mechones (Zülüflü Baltacılar Kışlası)")
KISLA_GIRIS = U("Bu altı yapı birlikte tek bir kışla topluluğudur: ocak, koğuş, mescit, külhan, hamam ve dinlenme salonu.",
                "These six buildings together form one barracks complex: the quarters, dormitory, mosque, furnace, bath and staff room.",
                "Estos seis edificios forman un único complejo de cuartel: los aposentos, el dormitorio, la mezquita, el horno, el baño y la sala de descanso.")

# Footprints of 14-19 merged for the model: the union of 14, 16, 17, 18 and 19 (precomputed; the build has no shapely) plus the slanted dormitory 15.
# Walls follow this outline; the roofs are drawn on the original rectangles (see sayfa.py KISLA tavan).
KISLA_R = [[319, 1578], [328, 1578], [328, 1548], [354, 1548], [354, 1578], [362, 1578], [362, 1550], [412, 1550], [412, 1594], [405, 1594], [405, 1625], [280, 1625], [280, 1677], [242, 1677], [242, 1623], [254, 1623], [254, 1578], [260, 1578], [260, 1539], [319, 1539]]
KISLA_R2 = [[283, 1630], [423, 1673], [412, 1733], [273, 1706]]
KISLA_M = [331, 1633]
KISLA_H = 22

# --- 2026-12-09: Sacred Relics exhibition (37-40 together) and the İftar Pavilion card
for _k in (37, 38, 39, 40):
    _n(_k, "Arzhane, Şadırvanlı Sofa, Has Oda Mescidi ve Has Oda bugün birbirine bağlı tek bir sergi oluşturur: Mukaddes Emanetler Sergisi.",
       "The Petition House (Arzhane), the Fountain Hall, the Privy Chamber Mosque and the Privy Chamber itself together form one connected exhibition today: the Sacred Relics.",
       "La Casa de las Peticiones (Arzhane), el Salón de la Fuente, la Mezquita de la Cámara Privada y la propia Cámara Privada forman hoy una sola exposición continua: las Sagradas Reliquias.")
_n(51, "Kameriye 1640'ta Sultan İbrahim zamanında, Sünnet Odası ile Bağdat Köşkü arasındaki mermer terasın üzerine yapıldı; teras IV. Murad döneminde Haliç yönüne doğru genişletilmişti.",
   "The bower was built in 1640 under Sultan Ibrahim on the marble terrace between the Circumcision Room and the Baghdad Pavilion; the terrace had been extended towards the Golden Horn in the time of Murad IV.",
   "El cenador se construyó en 1640, bajo el sultán Ibrahim, en la terraza de mármol entre la Sala de la Circuncisión y el Pabellón de Bagdad; la terraza se había ampliado hacia el Cuerno de Oro en tiempos de Murad IV.")
_n(51, "Terasın kenarında, yaldızlı bronz bir örtünün altında açık bir oturma yeridir; Haliç'e ve şehre bakar.",
   "It is an open sitting place at the edge of the terrace under a gilded bronze canopy, facing the Golden Horn and the city.",
   "Es un lugar de asiento abierto en el borde de la terraza, bajo un dosel de bronce dorado, frente al Cuerno de Oro y la ciudad.")
_n(51, "Padişahın Ramazan'da iftar vaktini burada beklediği düşünülür; İftariye adı da buradan gelir.",
   "It is thought that the sultan waited here for sunset to break the Ramadan fast, which is where the name İftariye (“place of breaking the fast”) comes from.",
   "Se piensa que el sultán esperaba aquí la puesta del sol para romper el ayuno de Ramadán, de donde viene el nombre İftariye («lugar donde se rompe el ayuno»).")
