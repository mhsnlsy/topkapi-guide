# Today's museum (kitchens, stables / Clock Museum, Imperial Mint museums), the tile guide (Tiles tab) and decoration dating.
# Added at the owner's request: this is present-day information, so keep it short on dates and say "check official information" in the UI, not here.
# Style rules as everywhere: common consensus, no researcher names, simple wording.
# ES maps the English text (as written here) to its Spanish text; sayfa.py adds it to the translation memory.
ES = {}


def T(en, tr, es):
    ES[en] = es
    return en, tr


def sec(en_h, en_t, tr_h, tr_t, es_h, es_t):
    ES[en_h] = es_h
    ES[en_t] = es_t
    return (en_h, en_t), (tr_h, tr_t)


# ---------------------------------------------------------------- tile guide (Tiles tab)
_CN = [
    sec("How to read what you see",
        "Three rules of thumb help in the palace. First, the Ottoman tiles you see here are mostly of the 17th century, and most of those in the Harem belong to the second half of that century. Second, the finest tile work outside the Harem is in the pavilions of the Fourth Courtyard, inside and out, and it is mostly İznik work. Third, gold leaf, gilded woodwork, golden colours and Rococo curves are usually later: mostly of the 18th century, with some of the early 19th. İznik tile making itself reached its high point at the end of the 16th and the beginning of the 17th century.",
        "Nasıl okunur",
        "Sarayda üç pratik kural işe yarar. Birincisi, burada gördüğünüz Osmanlı çinilerinin çoğu 17. yüzyıldandır; Harem'dekilerin çoğu da bu yüzyılın ikinci yarısına aittir. İkincisi, Harem dışındaki en güzel çini işçiliği Dördüncü Avlu'daki köşklerin içinde ve dışındadır ve çoğunlukla İznik işidir. Üçüncüsü, altın varak, yaldızlı ahşap, altın renkleri ve rokoko kıvrımları genellikle daha geç dönemdir: çoğu 18. yüzyıldan, bir kısmı 19. yüzyıl başındandır. İznik çiniciliğinin zirvesi ise 16. yüzyılın sonu ile 17. yüzyılın başıdır.",
        "Cómo leer lo que se ve",
        "Tres reglas prácticas ayudan en el palacio. Primera: los azulejos otomanos que se ven aquí son en su mayoría del siglo XVII, y la mayoría de los del Harén pertenecen a la segunda mitad de ese siglo. Segunda: la mejor obra de azulejería fuera del Harén está en los pabellones del Cuarto Patio, por dentro y por fuera, y es sobre todo obra de İznik. Tercera: la hoja de oro, la madera dorada, los tonos dorados y las curvas rococó suelen ser posteriores: en su mayoría del siglo XVIII, con algo de principios del XIX. La propia producción de İznik alcanzó su punto álgido a finales del siglo XVI y comienzos del XVII."),
    sec("What İznik tiles are",
        "İznik is a town in north-west Anatolia, about 90 kilometres from Istanbul, known in antiquity as Nicaea. From the late 15th century its workshops made pottery and tiles from a hard white material called fritware, or stonepaste. It is not ordinary clay: it is mostly ground quartz mixed with powdered glass and a little clay. The Ottoman court admired Chinese blue-and-white porcelain, which the sultans collected in great numbers, and İznik first set out to match it.",
        "İznik çinisi nedir",
        "İznik, Anadolu'nun kuzeybatısında, İstanbul'a yaklaşık 90 kilometre uzaklıkta, antik çağda Nikaia adıyla bilinen bir kenttir. 15. yüzyılın sonlarından itibaren atölyeleri, frit hamur ya da taş hamur denen sert beyaz bir malzemeden çanak çömlek ve çini üretti. Bu sıradan kil değildir: çoğunlukla öğütülmüş kuvars, toz cam ve az miktarda kilden oluşur. Osmanlı sarayı, sultanların çok sayıda topladığı Çin mavi-beyaz porselenine hayrandı; İznik işe önce onu yakalamaya çalışarak başladı.",
        "Qué son los azulejos de İznik",
        "İznik es una ciudad del noroeste de Anatolia, a unos 90 kilómetros de Estambul, conocida en la Antigüedad como Nicea. Desde finales del siglo XV sus talleres fabricaron cerámica y azulejos con un material blanco y duro llamado fritware o pasta de piedra. No es arcilla corriente: es sobre todo cuarzo molido mezclado con vidrio en polvo y un poco de arcilla. La corte otomana admiraba la porcelana china azul y blanca, que los sultanes coleccionaron en gran cantidad, e İznik empezó por tratar de igualarla."),
    sec("How a tile was made",
        "The shaped body was covered with a thin white coat, the slip. The design was painted on it with mineral colours, a clear glaze was laid over the painting, and the piece was fired at about 900 °C. Because the colours lie under the glaze, they stay bright and the surface is smooth and glassy. The designs were drawn by painters of the court studio in Istanbul, and the İznik workshops carried them out, often in very large orders.",
        "Bir çini nasıl yapılırdı",
        "Biçimlendirilen hamurun üzeri ince beyaz bir astarla kaplanırdı. Desen mineral boyalarla bu astarın üzerine çizilir, üzerine saydam bir sır sürülür ve parça yaklaşık 900 °C'de pişirilirdi. Renkler sırın altında kaldığı için canlılığını korur, yüzey düzgün ve camsı olur. Desenleri İstanbul'daki saray nakkaşhanesinin ressamları çizer, İznik atölyeleri de çoğu zaman çok büyük siparişler halinde uygulardı.",
        "Cómo se hacía un azulejo",
        "El cuerpo ya modelado se cubría con una fina capa blanca, el engobe. El diseño se pintaba encima con colores minerales, se aplicaba un vidriado transparente sobre la pintura y la pieza se cocía a unos 900 °C. Como los colores quedan bajo el vidriado, se mantienen vivos y la superficie es lisa y vítrea. Los diseños los dibujaban los pintores del taller de la corte en Estambul y los talleres de İznik los ejecutaban, a menudo en pedidos muy grandes."),
    sec("Colours and designs through the centuries",
        "Colour helps to date İznik work. The earliest pieces, from about 1480, are cobalt blue on white. Turquoise joins the blue around 1520, and in the middle of the century sage green and a pale purple appear. About 1560 a thick, slightly raised tomato red arrives, together with a brighter emerald green. The designs change too. Early work uses scrolling leaves and the spirals of the so-called Golden Horn style, then come long serrated leaves with rosettes (the saz style), and from the 1560s natural flowers, above all tulips, carnations, roses and hyacinths, together with cypress trees and cloud bands borrowed from China.",
        "Yüzyıllar boyunca renkler ve desenler",
        "Renk, İznik işlerini tarihlendirmeye yardım eder. En eski parçalar, 1480 dolaylarından, beyaz üzerine kobalt mavisidir. Turkuaz 1520 dolaylarında maviye eşlik eder; yüzyılın ortasında adaçayı yeşili ve soluk mor görünür. 1560 dolaylarında kalın, hafif kabarık domates kırmızısı ve daha parlak bir zümrüt yeşili gelir. Desenler de değişir. Erken işlerde kıvrık yapraklar ve “Haliç işi” denen sarmallar kullanılır, sonra uzun tırtıklı yapraklar ve rozetler (saz üslubu) gelir; 1560'lardan sonra ise doğal çiçekler, özellikle lale, karanfil, gül ve sümbül, yanlarında servi ağaçları ve Çin'den alınan bulut bantlarıyla yer alır.",
        "Colores y diseños a lo largo de los siglos",
        "El color ayuda a fechar la obra de İznik. Las piezas más antiguas, de hacia 1480, son de azul cobalto sobre blanco. El turquesa se une al azul hacia 1520, y a mediados de siglo aparecen el verde salvia y un morado pálido. Hacia 1560 llega un rojo tomate espeso y algo en relieve, junto con un verde esmeralda más brillante. También cambian los diseños. La obra temprana usa hojas enroscadas y las espirales del llamado estilo del Cuerno de Oro; después vienen las hojas largas y dentadas con rosetas (el estilo saz) y, desde la década de 1560, flores naturales, sobre todo tulipanes, claveles, rosas y jacintos, junto con cipreses y bandas de nubes tomadas de China."),
    sec("The high point",
        "The best İznik tile work belongs to the years from about 1560 to the early 17th century. The court ordered tiles on an enormous scale for the buildings of the architect Sinan: the Süleymaniye Mosque (finished 1557), the mosque of Rüstem Pasha (about 1563) and the tomb of Suleiman (1567). The big rebuilding of the Harem apartments about 1578, under Murad III, brought another great order to İznik. The last large building covered in İznik tiles was the Sultan Ahmed Mosque, the Blue Mosque, finished in 1616, which has some 20,000 of them.",
        "Zirve dönemi",
        "En iyi İznik çini işçiliği yaklaşık 1560'tan 17. yüzyıl başına kadar olan yıllara aittir. Saray, mimar Sinan'ın yapıları için büyük ölçekte çini sipariş etti: Süleymaniye Camii (1557'de bitti), Rüstem Paşa Camii (1563 dolayları) ve Kanuni'nin türbesi (1567). III. Murad döneminde, 1578 dolaylarında Harem dairelerinin büyük yenilenmesi İznik'e bir büyük sipariş daha getirdi. İznik çinileriyle kaplanan son büyük yapı, 1616'da biten ve yaklaşık 20.000 çini içeren Sultanahmed Camii'dir.",
        "El punto álgido",
        "La mejor obra de azulejería de İznik pertenece a los años que van de 1560 aproximadamente a principios del siglo XVII. La corte encargó azulejos a gran escala para los edificios del arquitecto Sinan: la mezquita de Solimán (terminada en 1557), la mezquita de Rüstem Pasha (hacia 1563) y el mausoleo de Solimán (1567). La gran reforma de los aposentos del Harén hacia 1578, bajo Murad III, supuso otro gran encargo para İznik. El último gran edificio cubierto de azulejos de İznik fue la mezquita del sultán Ahmed, la Mezquita Azul, terminada en 1616, que tiene unos 20.000."),
    sec("Decline, and Kütahya",
        "From the late 16th century the quality of İznik work fell. The court's patronage weakened, prices were fixed while costs rose, and Chinese porcelain came in large amounts. By the middle of the 17th century only a few kilns were still working, and early in the 18th century İznik production ended. Kütahya, another pottery town, had made ceramics since early Ottoman times, in a looser style of its own. In the 17th century İznik and Kütahya tiles were often used side by side, and in the 18th century tiles for the palace also came from Kütahya and from a small workshop at the Tekfur Palace in Istanbul.",
        "Gerileme ve Kütahya",
        "16. yüzyılın sonlarından itibaren İznik işçiliğinin kalitesi düştü. Sarayın himayesi zayıfladı, maliyetler artarken fiyatlar sabit tutuldu ve Çin porseleni büyük miktarlarda gelmeye başladı. 17. yüzyılın ortasında yalnız birkaç fırın çalışıyordu; 18. yüzyılın başında İznik üretimi sona erdi. Başka bir çömlekçilik kenti olan Kütahya, Osmanlı'nın ilk dönemlerinden beri kendine özgü, daha serbest bir üslupla seramik üretmişti. 17. yüzyılda İznik ve Kütahya çinileri çoğu kez yan yana kullanıldı; 18. yüzyılda saray için çini Kütahya'dan ve İstanbul'da Tekfur Sarayı'ndaki küçük bir atölyeden de geldi.",
        "El declive y Kütahya",
        "Desde finales del siglo XVI la calidad de la obra de İznik cayó. El mecenazgo de la corte se debilitó, los precios se mantuvieron fijos mientras subían los costes y llegó porcelana china en grandes cantidades. A mediados del siglo XVII solo quedaban en marcha unos pocos hornos, y a principios del XVIII la producción de İznik terminó. Kütahya, otra ciudad de alfareros, hacía cerámica desde los primeros tiempos otomanos, con un estilo propio más suelto. En el siglo XVII los azulejos de İznik y de Kütahya se usaron a menudo juntos y, en el XVIII, los azulejos del palacio llegaron también de Kütahya y de un pequeño taller del Palacio de Tekfur, en Estambul."),
    sec("The Harem: tiles of the second half of the 17th century",
        "The Harem was badly damaged in the great fire of 1665, and its rebuilding covered many walls with tiles. Most of the Harem's tiles are therefore of the 17th century, mainly of its second half, and İznik and Kütahya tiles are often used together. There are also older tiles from Murad III's time, a few from the 18th-century Tekfur Palace workshop, and some European tiles. Good places to look are the Black Eunuchs' courtyard and mosque, whose 17th-century tiles include views of Mecca; the dormitory of the palace guards beside the gate; the Imperial Hall (Hünkâr Sofası), with blue flowers on a white ground and a band of inscription; and the apartment of the Valide Sultan with the vestibule beside it.",
        "Harem: 17. yüzyılın ikinci yarısının çinileri",
        "Harem 1665'teki büyük yangında ağır hasar gördü; yeniden yapılırken pek çok duvar çiniyle kaplandı. Bu yüzden Harem'in çinilerinin çoğu 17. yüzyıla, ağırlıkla da bu yüzyılın ikinci yarısına aittir ve İznik ile Kütahya çinileri çoğu kez birlikte kullanılmıştır. III. Murad dönemine ait daha eski çiniler, 18. yüzyıl Tekfur Sarayı atölyesinden birkaç parça ve bazı Avrupa çinileri de vardır. Bakılacak iyi yerler şunlardır: 17. yüzyıl çinilerinde Mekke görünümleri bulunan Karaağalar taşlığı ve mescidi; kapının yanındaki saray muhafızları koğuşu; beyaz zemin üzerinde mavi çiçekler ve bir yazı kuşağı taşıyan Hünkâr Sofası; Valide Sultan Dairesi ve yanındaki sofa.",
        "El Harén: azulejos de la segunda mitad del siglo XVII",
        "El Harén sufrió graves daños en el gran incendio de 1665 y su reconstrucción cubrió muchos muros de azulejos. Por eso la mayoría de los azulejos del Harén son del siglo XVII, sobre todo de su segunda mitad, y los de İznik y los de Kütahya se usan a menudo juntos. También hay azulejos más antiguos de la época de Murad III, unos pocos del taller del Palacio de Tekfur del siglo XVIII y algunos azulejos europeos. Buenos lugares para mirar son el patio y la mezquita de los Eunucos Negros, cuyos azulejos del siglo XVII incluyen vistas de La Meca; el dormitorio de los guardias del palacio junto a la puerta; el Salón Imperial (Hünkâr Sofası), con flores azules sobre fondo blanco y una banda de inscripción; y los aposentos de la Valide Sultan con el vestíbulo contiguo."),
    sec("The apartment of Murad III",
        "The Privy Chamber of Murad III, from about 1578 and traditionally ascribed to Sinan, is the oldest and finest surviving room of the Harem and has kept its original interior. Its walls and its fireplace are covered with 16th-century İznik tiles with long saz leaves and flowers, among the best of their time. Look also at the painted dome and at the marble fountain, whose water was meant to muffle the sultan's conversations.",
        "III. Murad'ın Has Odası",
        "III. Murad'ın Has Odası, 1578 dolaylarına ait ve geleneksel olarak Sinan'a atfedilir; Harem'in günümüze ulaşan en eski ve en güzel odasıdır, özgün iç düzenini korumuştur. Duvarları ve ocağı, uzun saz yaprakları ve çiçekler taşıyan 16. yüzyıl İznik çinileriyle kaplıdır; bunlar kendi çağlarının en iyileri arasındadır. Boyalı kubbeye ve suyu padişahın konuşmalarını örtmek için tasarlanan mermer çeşmeye de bakın.",
        "Los aposentos de Murad III",
        "La Cámara Privada de Murad III, de hacia 1578 y atribuida tradicionalmente a Sinan, es la sala más antigua y más hermosa que se conserva en el Harén y mantiene su interior original. Sus muros y su chimenea están cubiertos de azulejos de İznik del siglo XVI con largas hojas saz y flores, entre los mejores de su tiempo. Fíjese también en la cúpula pintada y en la fuente de mármol, cuyo agua debía amortiguar las conversaciones del sultán."),
    sec("The pavilions of the Fourth Courtyard",
        "The Revan Pavilion (1635–36) and the Baghdad Pavilion (1638–39) were built by Murad IV to mark his victories, and both are covered with tiles inside and out. The tiles are mostly İznik work, with panels that copy older 16th-century designs; the outer panels of the Baghdad Pavilion resemble Kütahya work in size and pattern, so the view is not unanimous. Beside them the Circumcision Room has large blue-and-white panels on its front. They are generally thought to be tiles of the 16th century, reused when the room took its present form in the 1640s.",
        "Dördüncü Avlu'daki köşkler",
        "Revan Köşkü (1635–36) ve Bağdat Köşkü (1638–39), IV. Murad'ın zaferlerini anmak için yaptırdığı yapılardır ve ikisi de içeride ve dışarıda çiniyle kaplıdır. Çiniler çoğunlukla İznik işidir ve 16. yüzyıldan kalma eski desenleri kopya eden panolar içerir; Bağdat Köşkü'nün dış panoları boyut ve desen bakımından Kütahya işine benzer, bu yüzden görüş birliği yoktur. Yanlarındaki Sünnet Odası'nın cephesinde büyük mavi-beyaz panolar vardır. Bunların genellikle 16. yüzyıl çinileri olduğu, oda 1640'larda bugünkü biçimini alırken yeniden kullanıldığı düşünülür.",
        "Los pabellones del Cuarto Patio",
        "El Pabellón de Revan (1635–36) y el Pabellón de Bagdad (1638–39) los mandó construir Murad IV para conmemorar sus victorias, y ambos están cubiertos de azulejos por dentro y por fuera. Los azulejos son sobre todo obra de İznik, con paneles que copian diseños más antiguos del siglo XVI; los paneles exteriores del Pabellón de Bagdad se parecen a la obra de Kütahya en tamaño y dibujo, de modo que la opinión no es unánime. A su lado, la Sala de la Circuncisión tiene grandes paneles azules y blancos en su fachada. Se suele pensar que son azulejos del siglo XVI, reutilizados cuando la sala adoptó su forma actual en la década de 1640."),
    sec("The Tile Art Gallery on the Mabeyn road",
        "In December 2025 the old passage that links the Mabeyn, the sultan's private side, with the Harem opened as the Mabeyn Road Tile Art Gallery. About 250 tiles are shown at first, from the 16th to the 19th century, so that one walk tells the story: the classical İznik style of the 16th century, the variety of the 17th, and the Kütahya work of the 18th with its European influence. Tulips, carnations, hyacinths and hatayi flowers appear, and so do landscapes and figures. Near the entrance is a 19th-century tile poem, and on the passage wall a long 16th-century inscription lists the sultans from Osman Gazi to Selim II. Until 2018 thousands of crates of tiles lay scattered in the Harem; since then about 9,500 pieces have been photographed and some 800 different patterns recorded.",
        "Mabeyn Yolu Çini Sanat Galerisi",
        "Mabeyn'i, yani padişahın özel kısmını Harem'e bağlayan eski geçit, Aralık 2025'te Mabeyn Yolu Çini Sanat Galerisi olarak ziyarete açıldı. İlk etapta 16. yüzyıldan 19. yüzyıla uzanan yaklaşık 250 çini sergileniyor; böylece tek bir yürüyüş hikâyeyi anlatıyor: 16. yüzyılın klasik İznik üslubu, 17. yüzyılın çeşitliliği ve 18. yüzyılın Avrupa etkili Kütahya işleri. Lale, karanfil, sümbül ve hatayi çiçekleri görülür, manzaralar ve figürler de vardır. Girişin yakınında 19. yüzyıldan bir çini kaside, geçit duvarında ise Osman Gazi'den II. Selim'e kadar sultanları sayan uzun bir 16. yüzyıl yazıtı bulunur. 2018'e kadar Harem'de binlerce sandık çini dağınık biçimde duruyordu; o günden bu yana yaklaşık 9.500 parça fotoğraflandı ve 800 kadar farklı desen kayda geçirildi.",
        "La Galería de Arte del Azulejo del camino de Mabeyn",
        "En diciembre de 2025 el antiguo pasadizo que une el Mabeyn, la parte privada del sultán, con el Harén se abrió como Galería de Arte del Azulejo del camino de Mabeyn. Al principio se exponen unos 250 azulejos, del siglo XVI al XIX, de modo que un solo paseo cuenta la historia: el estilo clásico de İznik del siglo XVI, la variedad del XVII y la obra de Kütahya del XVIII con su influencia europea. Aparecen tulipanes, claveles, jacintos y flores hatayi, y también paisajes y figuras. Cerca de la entrada hay un poema en azulejos del siglo XIX, y en el muro del pasadizo una larga inscripción del siglo XVI enumera a los sultanes desde Osman Gazi hasta Selim II. Hasta 2018 miles de cajas de azulejos estaban dispersas en el Harén; desde entonces se han fotografiado unas 9.500 piezas y se han registrado unos 800 dibujos distintos."),
    sec("Gold and Rococo: the later layer",
        "Gilded wood, gold-coloured paint, mirrors, curving Rococo and Baroque scrolls and painted views of gardens and the Bosphorus belong to a later fashion that reached the palace from Europe. Most of it dates from the 18th century, with some additions of the early 19th. Ahmed III's dining room (about 1705) has panels of painted fruit and flowers, and the Imperial Hall was redecorated in the Baroque manner under Osman III (1754–57). So when a room glitters with gold, think of the 18th century; when it is lined with blue, white and red tiles, think of the 17th, or the 16th.",
        "Altın ve rokoko: sonraki katman",
        "Yaldızlı ahşap, altın renkli boya, aynalar, kıvrımlı rokoko ve barok süsler ve bahçe ile Boğaz manzaraları, Avrupa'dan saraya gelen daha geç bir modaya aittir. Çoğu 18. yüzyıldandır; bir kısmı 19. yüzyıl başında eklenmiştir. III. Ahmed'in Yemiş Odası'nda (1705 dolayları) boyalı meyve ve çiçek panoları vardır; Hünkâr Sofası ise III. Osman döneminde (1754–57) barok üslupla yeniden süslenmiştir. Bu yüzden bir oda altınla parlıyorsa 18. yüzyılı düşünün; mavi, beyaz ve kırmızı çinilerle kaplıysa 17. yüzyılı, hatta 16. yüzyılı.",
        "El oro y el rococó: la capa posterior",
        "La madera dorada, la pintura de tono dorado, los espejos, las volutas curvas rococó y barrocas y las vistas pintadas de jardines y del Bósforo pertenecen a una moda posterior que llegó al palacio desde Europa. La mayor parte es del siglo XVIII, con algunas adiciones de principios del XIX. El comedor de Ahmed III (hacia 1705) tiene paneles de frutas y flores pintadas, y el Salón Imperial se redecoró al estilo barroco bajo Osman III (1754–57). Así que cuando una sala brilla de oro, piense en el siglo XVIII; cuando está revestida de azulejos azules, blancos y rojos, piense en el XVII, o en el XVI."),
    sec("A rough guide for the eye",
        "Only blue and white, with scrolling leaves: early or early-middle 16th century, or later copies of such work. Sage green and a pale purple: about 1540 to 1555. A thick tomato red with emerald green, and tulips, carnations, roses and hyacinths: the late 16th and early 17th century, the high point. Softer, paler colours and larger, looser flowers: later 17th century, often Kütahya. Baskets, vases, landscapes and European-style scenes: 18th century. Rooms with gold, mirrors and painted views instead of tiles: mostly 18th century. These are rules of thumb, not proof; many panels were repaired with tiles of other dates.",
        "Göz için kaba bir rehber",
        "Yalnız mavi-beyaz, kıvrık yapraklı: 16. yüzyılın başı ya da ilk yarısı, ya da bu işlerin sonraki kopyaları. Adaçayı yeşili ve soluk mor: yaklaşık 1540–1555. Kalın domates kırmızısı ile zümrüt yeşili, lale, karanfil, gül ve sümbül: 16. yüzyılın sonu ve 17. yüzyılın başı, yani zirve. Daha yumuşak, soluk renkler ve daha büyük, serbest çiçekler: 17. yüzyılın sonraki yarısı, çoğunlukla Kütahya. Sepetler, vazolar, manzaralar ve Avrupa tarzı sahneler: 18. yüzyıl. Çini yerine altın, ayna ve boyalı manzaralı odalar: çoğunlukla 18. yüzyıl. Bunlar kaba kurallardır, kanıt değil; birçok pano farklı tarihli çinilerle onarılmıştır.",
        "Una guía aproximada para el ojo",
        "Solo azul y blanco, con hojas enroscadas: principios o primera mitad del siglo XVI, o copias posteriores de esa obra. Verde salvia y morado pálido: de 1540 a 1555 aproximadamente. Rojo tomate espeso con verde esmeralda, y tulipanes, claveles, rosas y jacintos: finales del siglo XVI y principios del XVII, el punto álgido. Colores más suaves y pálidos y flores más grandes y sueltas: segunda mitad del siglo XVII, a menudo de Kütahya. Cestas, jarrones, paisajes y escenas de estilo europeo: siglo XVIII. Salas con oro, espejos y vistas pintadas en lugar de azulejos: sobre todo del siglo XVIII. Son reglas prácticas, no pruebas; muchos paneles se repararon con azulejos de otras fechas."),
]

_L = ("About the tiles", "Çini hakkında", "Sobre los azulejos")
_T = ("Tiles of the Palace (İznik and Kütahya)", "Sarayın çinileri (İznik ve Kütahya)", "Los azulejos del palacio (İznik y Kütahya)")
_D = ("Where the palace's tiles come from, how they were made, how to date them by eye, and where to find the best ones.",
      "Sarayın çinilerinin nereden geldiği, nasıl yapıldığı, gözle nasıl tarihlendirileceği ve en iyilerinin nerede bulunacağı.",
      "De dónde vienen los azulejos del palacio, cómo se hacían, cómo fecharlos a simple vista y dónde están los mejores.")
for _x in (_L, _T, _D):
    ES[_x[0]] = _x[2]
CN = {
    "en": dict(l=_L[0], t=_T[0], d=_D[0], s=[a for a, b in _CN]),
    "tr": dict(l=_L[1], t=_T[1], d=_D[1], s=[b for a, b in _CN]),
}

# ---------------------------------------------------------------- additions to existing intro cards (heading to insert after -> sections)
_AV = [sec("The Second Courtyard as a museum today",
           "Two parts of the Second Courtyard are easy to miss. In the kitchens, on the Marmara side, rooms show how the palace cooked, served coffee and stored food, and the sherbet house shows its sweets, sherbets and remedies. In the Royal Stables the Clock Museum shows more than three hundred clocks and watches, many of them made for or given to the sultans. Both are described on their own cards in the plan.",
           "İkinci Avlu bugün bir müze olarak",
           "İkinci Avlu'nun iki bölümü gözden kaçmaya yatkındır. Marmara cephesindeki mutfaklarda, sarayın nasıl yemek pişirdiğini, kahve ikram ettiğini ve yiyecek sakladığını gösteren salonlar vardır; Şerbethane ise saray tatlılarını, şerbetlerini ve macunlarını sergiler. Has Ahırlar'da Saat Müzesi, çoğu padişahlar için yapılmış ya da onlara armağan edilmiş üç yüzden fazla saati gösterir. İkisi de plandaki kendi kartlarında anlatılmıştır.",
           "El Segundo Patio como museo hoy",
           "Dos partes del Segundo Patio pasan fácilmente inadvertidas. En las cocinas, del lado del mar de Mármara, hay salas que muestran cómo cocinaba el palacio, cómo servía el café y cómo guardaba los alimentos, y la casa de los sorbetes muestra sus dulces, sorbetes y remedios. En las Caballerizas Reales el Museo de Relojes expone más de trescientos relojes, muchos de ellos hechos para los sultanes o regalados a ellos. Ambos se describen en sus propias fichas del plano.")]

# the five museums have their own card (DM) in darphane.py; the First Courtyard introduction only points to it
import darphane
ES.update(darphane.ES)
DM = darphane.DM
_BC = [darphane.BC_SEC]

_HG = [sec("What the decoration tells you",
           "In the Harem the decoration is a quick way to date a room. Tiles in blue, white and red are mostly from the rebuilding after the fire of 1665, so of the second half of the 17th century, with a few of the 16th century in the apartment of Murad III. Gold leaf, gilded woodwork, mirrors, Rococo curves and painted landscapes are mostly of the 18th century, with some of the early 19th. The Tiles tab of the model and the tile guide explain İznik tiles in more detail, and the Tile Art Gallery on the Mabeyn road shows tiles from the Harem stores.",
           "Süslemeler ne anlatır",
           "Harem'de süsleme, bir odayı tarihlendirmenin hızlı bir yoludur. Mavi, beyaz ve kırmızı çiniler çoğunlukla 1665 yangınından sonraki yeniden yapımdandır, yani 17. yüzyılın ikinci yarısına aittir; III. Murad'ın dairesinde 16. yüzyıldan birkaç örnek vardır. Altın varak, yaldızlı ahşap, aynalar, rokoko kıvrımlar ve boyalı manzaralar çoğunlukla 18. yüzyıldandır, bir kısmı 19. yüzyıl başındandır. Modeldeki Çini sekmesi ve çini rehberi İznik çinilerini daha ayrıntılı anlatır; Mabeyn Yolu Çini Sanat Galerisi ise Harem depolarındaki çinileri gösterir.",
           "Lo que cuenta la decoración",
           "En el Harén, la decoración es una forma rápida de fechar una sala. Los azulejos azules, blancos y rojos son sobre todo de la reconstrucción posterior al incendio de 1665, es decir, de la segunda mitad del siglo XVII, con unos pocos del siglo XVI en los aposentos de Murad III. La hoja de oro, la madera dorada, los espejos, las curvas rococó y los paisajes pintados son sobre todo del siglo XVIII, con algo de principios del XIX. La pestaña Azulejos del modelo y la guía de azulejos explican con más detalle los azulejos de İznik, y la Galería de Arte del Azulejo del camino de Mabeyn muestra azulejos de los almacenes del Harén.")]


def _ek(g, head_en, new):
    """insert new (en, tr) sections after the section with the given English heading"""
    i = [h for h, _ in g["en"]["s"]].index(head_en) + 1
    for k, lang in enumerate(("en", "tr")):
        for j, s in enumerate(new):
            g[lang]["s"].insert(i + j, s[k])


def uygula(GN, BC, AV, HG):
    _ek(AV, "The palace kitchens", _AV)
    _ek(BC, "The Mint and the service buildings", _BC)
    _ek(HG, "Privacy and the way in", _HG)


# ---------------------------------------------------------------- extra sentences for plan entries: n -> [(tr, en)]
EK = {
    6: [
        T("Today the kitchens are museum rooms. Behind the row of chimneys are halls on the palace kitchen of the 15th to 18th century, on the kitchen of the 19th century and on the sweet-makers' workshop (Helvahane).",
          "Bugün mutfaklar müze salonlarıdır. Bacalar dizisinin ardında 15.–18. yüzyıl saray mutfağına, 19. yüzyıl mutfağına ve helvahaneye ayrılmış salonlar vardır.",
          "Hoy las cocinas son salas de museo. Detrás de la hilera de chimeneas hay salas sobre la cocina del palacio de los siglos XV al XVIII, sobre la cocina del siglo XIX y sobre el taller de los confiteros (Helvahane)."),
        T("The kitchen equipment on show includes knives, cleavers, a mincer, large cooking pots and copper jugs, and the trays, covers and travelling bowls used to serve food at the sultan's table.",
          "Sergilenen mutfak eşyası arasında bıçaklar, satırlar, kıyma makinesi, büyük pişirme kazanları ve bakır güğümler ile padişahın sofrasında yemek sunmakta kullanılan tepsiler, kapaklar ve sefer taşları vardır.",
          "Entre los utensilios de cocina expuestos hay cuchillos, cuchillas, una picadora, grandes ollas de cocinar y jarras de cobre, y las bandejas, tapas y cuencos de viaje que se usaban para servir la comida en la mesa del sultán."),
        T("A room called “Coffee in the Palace” shows roasting pans, coffee pots and ewers, and the cups and cup holders of the ceremonial coffee service.",
          "“Saray'da Kahve” adlı salonda kavurma tavaları, kahve güğümleri ve ibrikleri ile törensel kahve takımının fincanları ve zarfları görülür.",
          "Una sala llamada «El café en el palacio» muestra tostadores, cafeteras y jarras, y las tazas y soportes del servicio ceremonial de café."),
        T("The pantry room holds copper vessels, glazed and unglazed pottery, and jars and large pots of Chinese and Japanese porcelain.",
          "Kiler salonunda bakır kaplar, sırlı ve sırsız seramikler ile Çin ve Japon porselenlerinden kavanozlar ve küpler bulunur.",
          "La sala de la despensa contiene recipientes de cobre, cerámica vidriada y sin vidriar, y tarros y grandes vasijas de porcelana china y japonesa."),
        T("Beside the kitchens are the cooks' dormitories, their small mosque, their bath and the tinning workshop, where copper pots were coated again; they were restored and opened to visitors in 2019.",
          "Mutfakların yanında aşçıların koğuşları, küçük mescitleri, hamamları ve bakır kapların yeniden kalaylandığı kalayhane bulunur; bunlar onarılıp 2019'da ziyarete açıldı.",
          "Junto a las cocinas están los dormitorios de los cocineros, su pequeña mezquita, su baño y el taller de estañado, donde se volvían a recubrir las ollas de cobre; se restauraron y se abrieron a los visitantes en 2019."),
        T("The sherbet house (Şerbethane) in the same buildings reopened in July 2026 with 452 objects, up from 174. It shows the dishes for the spring festival of Nevruz, silver and tombak pieces, aşure bowls, sweet dishes, sherbet jugs and glasses, incense burners and rosewater sprinklers; medicinal pastes were made here under the chief physician.",
          "Aynı yapılar içindeki Şerbethane, eser sayısı 174'ten 452'ye çıkarılarak Temmuz 2026'da yeniden açıldı. Nevruz için porselen kaplar, gümüş ve tombak eserler, aşure bardakları, tatlı kapları, şerbet küpleri ve bardakları, buhurdanlar ve gülabdanlar sergilenir; hekimbaşının gözetiminde burada şifalı macunlar yapılırdı.",
          "La casa de los sorbetes (Şerbethane), en los mismos edificios, reabrió en julio de 2026 con 452 objetos, frente a los 174 anteriores. Muestra los platos para la fiesta de primavera del Nevruz, piezas de plata y de tombac, cuencos de aşure, fuentes de dulces, jarras y vasos de sorbete, pebeteros y rociadores de agua de rosas; aquí se preparaban pastas medicinales bajo la dirección del médico jefe."),
        T("The palace's great porcelain collection is now shown in the new Porcelain Museum in the First Courtyard, in the Imperial Mint.",
          "Sarayın büyük porselen koleksiyonu artık Birinci Avlu'daki Darphane'de yeni Porselen Müzesi'nde sergileniyor.",
          "La gran colección de porcelana del palacio se muestra ahora en el nuevo Museo de la Porcelana, en el Primer Patio, dentro de la Casa de la Moneda."),
    ],
    22: [
        T("Today the Royal Stables house the Clock Museum, “Time and Art at Topkapı”, opened in November 2025. The old hall of the Master of the Horse was restored for it.",
          "Bugün Has Ahırlar'da, Kasım 2025'te açılan “Topkapı Sarayı'nda Zaman ve Sanat” adlı Saat Müzesi bulunur. İmrahor'un eski odası bunun için onarıldı.",
          "Hoy las Caballerizas Reales albergan el Museo de Relojes, «El tiempo y el arte en Topkapı», abierto en noviembre de 2025. Para ello se restauró la antigua sala del Maestro de Caballos."),
        T("Of about 380 clocks and watches in the palace collection, more than 300, all restored and in working order, are on show, many for the first time.",
          "Saray koleksiyonundaki yaklaşık 380 saatten, tamamı onarılmış ve çalışır durumdaki 300'den fazlası sergileniyor; çoğu ilk kez görülüyor.",
          "De unos 380 relojes de mesa y de bolsillo de la colección del palacio, se exponen más de 300, todos restaurados y en funcionamiento, muchos por primera vez."),
        T("The halls are arranged by type: Turkish clocks, tall longcase clocks (some about 3.5 metres high), wall clocks, pocket watches, table clocks, decorative clocks in the form of objects, and measuring instruments such as astrolabes.",
          "Salonlar türlere göre düzenlenmiştir: Türk saatleri, boy saatleri (bazıları yaklaşık 3,5 metre yüksekliğinde), duvar saatleri, cep saatleri, masa saatleri, nesne biçimli dekoratif saatler ve usturlap gibi ölçüm aletleri.",
          "Las salas se organizan por tipos: relojes turcos, relojes de caja alta (algunos de unos 3,5 metros), relojes de pared, relojes de bolsillo, relojes de sobremesa, relojes decorativos con forma de objetos e instrumentos de medida como astrolabios."),
        T("A special gallery brings the work of Ottoman clockmakers together for the first time, with pieces signed by Ahmed Eflaki Dede and Süleyman Leziz and a 16th-century clock that is among the oldest made in Turkey.",
          "Özel bir bölüm Osmanlı saat ustalarının eserlerini ilk kez bir araya getirir; Ahmed Eflaki Dede ve Süleyman Leziz imzalı parçalar ile Türkiye'de yapılmış en eski saatlerden biri olan 16. yüzyıldan bir saat burada görülür.",
          "Una galería especial reúne por primera vez la obra de los relojeros otomanos, con piezas firmadas por Ahmed Eflaki Dede y Süleyman Leziz y un reloj del siglo XVI que es de los más antiguos fabricados en Turquía."),
        T("Most of the collection came to the palace as gifts and purchases from Europe: French, German and English clocks, a pendulum clock with views of Istanbul made for Mahmud II, said to be one of only seven of its kind, and a Russian table clock with a griffin given to Abdulhamid II.",
          "Koleksiyonun çoğu saraya Avrupa'dan armağan ve satın alma yoluyla geldi: Fransız, Alman ve İngiliz saatleri, II. Mahmud için yapılmış İstanbul görünümlü, türünün yalnız yedi örneğinden biri sayılan bir pandül ve II. Abdülhamid'e armağan edilen grifon figürlü Rus yapımı bir masa saati.",
          "La mayor parte de la colección llegó al palacio como regalos y compras de Europa: relojes franceses, alemanes e ingleses, un reloj de péndulo con vistas de Estambul hecho para Mahmud II, que se dice que es uno de solo siete de su clase, y un reloj de sobremesa ruso con un grifo regalado a Abdülhamid II."),
        T("A small workshop in the museum shows how clocks were mended, with tools and study pieces.",
          "Müzedeki küçük bir atölye, aletler ve etüt parçalarıyla saatlerin nasıl onarıldığını gösterir.",
          "Un pequeño taller del museo muestra cómo se arreglaban los relojes, con herramientas y piezas de estudio."),
    ],
}
# EK entries are (en, tr) pairs from T(); ek_metin wants (tr, en)
EK = {n: [(tr, en) for en, tr in l] for n, l in EK.items()}

# ---------------------------------------------------------------- Imperial Mint building card (k31): EN, TR
BA31_EN = ("Early 18th c. (1727) on this site; museums since 2026.", [
    "The mint where the state struck its coins. Coins are said to have been struck here already in the 17th century; the main mint moved to this site in the early 18th and became one of the largest workplaces in Istanbul.",
    "Since late October 2026 it has been open as five museums: cartography, calligraphy, palace porcelain, the mint and industrial instruments, and the royal armoury. The button below opens the guide to them.",
    "It is the largest museum area of the palace: about 10,500 objects in 46 halls. Plan at least one hour, about two hours for all five museums.",
])
BA31_TR = (18, "Bugünkü yerinde 18. yüzyıl başı (1727); 2026'dan beri müze.", [
    "Devletin sikke bastığı darphane. Burada 17. yüzyılda da sikke basıldığı söylenir; ana darphane 18. yüzyılın başında bu yere taşındı ve İstanbul'un en büyük iş yerlerinden biri oldu.",
    "Ekim 2026'nın sonundan beri beş müze olarak açıktır: harita, hat, saray porselenleri, darphane ve endüstri araçları, saray silahları. Aşağıdaki düğme müzelerin rehberini açar.",
    "Sarayın en büyük müze alanıdır: 46 salonda yaklaşık 10.500 eser. En az bir saat, beşini de görmek için yaklaşık iki saat ayırın.",
])
ES[BA31_EN[0]] = "Principios del siglo XVIII (1727) en este lugar; museos desde 2026."
ES[BA31_EN[1][0]] = "La ceca donde el Estado acuñaba su moneda. Se dice que aquí ya se acuñaba en el siglo XVII; la ceca principal se trasladó a este lugar a principios del XVIII y llegó a ser uno de los mayores centros de trabajo de Estambul."
ES[BA31_EN[1][1]] = "Desde finales de octubre de 2026 está abierta como cinco museos: cartografía, caligrafía, porcelana del palacio, la ceca y los instrumentos industriales, y la armería real. El botón de abajo abre la guía de los museos."
ES[BA31_EN[1][2]] = "Es la mayor zona de museos del palacio: unos 10.500 objetos en 46 salas. Calcule al menos una hora, unas dos horas para los cinco museos."
