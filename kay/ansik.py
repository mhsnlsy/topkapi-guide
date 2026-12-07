# Encyclopedia articles. A(id,type,title_en,title_tr,"aliases_en|..","aliases_tr|..",text_en,text_tr,related="ids",nums=[plan numbers])
# Links in the texts are made automatically from the aliases; `related` and `nums` add links that no word shows.
ART=[]
def A(i,t,te,tt,ae,at,xe,xt,rel="",nums=()):
    ART.append(dict(id=i,k=t,t=dict(en=te,tr=tt),a=dict(en=[x for x in ae.split('|') if x],tr=[x for x in at.split('|') if x]),x=dict(en=xe,tr=xt),rel=rel.split(),nums=list(nums)))

# ---- the palace and its parts
A('saray','place',"Topkapı Palace","Topkapı Sarayı","Topkapı Palace|New Palace","Topkapı Sarayı|Yeni Saray|Sarây-ı Cedîd",
"The main residence of the Ottoman sultans and the seat of government for about four centuries. It was begun under Mehmed II in the 1460s and was added to by later sultans. It is laid out as courtyards that become more private one after another: the First Courtyard, the Second Courtyard of government, the Third Courtyard of the Enderun, the Fourth Courtyard of pavilions and gardens, and the Harem.",
"Osmanlı padişahlarının yaklaşık dört yüzyıl boyunca asıl ikametgâhı ve devletin yönetim merkezi. Yapımı 1460'larda Fatih döneminde başladı; sonraki padişahlar eklemeler yaptı. Birbiri ardınca özelleşen avlular hâlinde düzenlenmiştir: Birinci Avlu, devlet işlerinin görüldüğü İkinci Avlu, Enderun'un bulunduğu Üçüncü Avlu, köşk ve bahçelerin Dördüncü Avlusu ve Harem.",
"avlu1 avlu2 avlu3 avlu4 harem mehmed2 fetih eskisaray dolmabahce muze")
A('avlu1','place',"First Courtyard","Birinci Avlu","First Courtyard","Birinci Avlu|Alay Meydanı",
"The outermost and largest courtyard, entered through the Imperial Gate. Service buildings stood here, and processions passed through it. Hagia Irene, the Imperial Mint and the palace bakeries belong to this area; the Gate of Salutation leads on to the Second Courtyard.",
"Bâb-ı Hümâyun'dan girilen en dıştaki ve en büyük avlu. Hizmet yapıları buradaydı, alaylar buradan geçerdi. Aya İrini, Darphane ve saray fırınları bu bölümdedir; Bâbüsselâm İkinci Avlu'ya açılır.",
"saray avlu2 surisultani alay babihumayun ayairini darphane firin",[1])
A('avlu2','place',"Second Courtyard","İkinci Avlu","Second Courtyard","İkinci Avlu|Divan Meydanı",
"The courtyard of government, between the Gate of Salutation and the Gate of Felicity. The Imperial Council met here, and the palace kitchens, the stables and the Halberdiers' Quarters stand around it. Great ceremonies and the pay day of the army were held in it.",
"Bâbüsselâm ile Bâbüssaâde arasındaki devlet avlusu. Divan-ı Hümâyun burada toplanırdı; saray mutfakları, Has Ahırlar ve Zülüflü Baltacılar koğuşu çevresindedir. Büyük törenler ve ulufe dağıtımı burada yapılırdı.",
"saray divan ulufe matbah halberdier adalet",[1,6,8,11,12,22])
A('avlu3','place',"Third Courtyard","Üçüncü Avlu","Third Courtyard|Enderun Courtyard","Üçüncü Avlu|Enderun Avlusu|Enderun Meydanı",
"The inner courtyard behind the Gate of Felicity. It held the Audience Chamber, the Enderun school and its dormitories, the Treasury and the Privy Chamber.",
"Bâbüssaâde'nin ardındaki iç avlu. Arz Odası, Enderun okulu ve koğuşları, Hazine ve Has Oda buradadır.",
"enderun hasoda hazine kutsal",[8,33,40,46,47])
A('avlu4','place',"Fourth Courtyard","Dördüncü Avlu","Fourth Courtyard|Tulip Garden","Dördüncü Avlu|Sofa-i Hümâyun|Lale Bahçesi",
"Terraces and gardens at the far end of the palace, with the sultan's pavilions looking over the Golden Horn and the Bosphorus.",
"Sarayın sonundaki teraslar ve bahçeler; padişahın Haliç'e ve Boğaz'a bakan köşkleri buradadır.",
"kosk lale murad4",[49,50,51,52,53,57])
A('harem','place',"The Harem","Harem","Harem","Harem|Harem-i Hümâyûn|Dârüssaâde",
"The private, guarded part of the palace where the sultan's mother, his consorts and children, and the women who served them lived. It grew greatly from the late 16th century. It was an ordered household with ranks and training, entered past the quarters of the black eunuchs.",
"Valide sultanın, padişahın kadınefendileri ve çocukları ile onlara hizmet eden kadınların yaşadığı, korunan özel bölüm. 16. yüzyılın sonundan itibaren çok büyüdü. Derece ve eğitim düzeni olan bir haneydi; girişi karaağaların dairelerinden geçerdi.",
"valide haseki kadinefendi ikbal cariye usta kizlar karaaga sehzade",[13,64,72,88,97,110])
A('surisultani','place',"Imperial Walls","Sur-ı Sultâni","Imperial Walls","Sur-ı Sultâni|Sur-i Sultani",
"The wall built under Mehmed II that separates the palace from the city on the land side; on the sea side the old Byzantine walls close the grounds.",
"Fatih'in yaptırdığı, sarayı kara tarafında şehirden ayıran sur; deniz tarafında alanı eski Bizans surları çevreler.","saray mehmed2 fetih avlu1")
A('eskisaray','place',"Old Palace","Eski Saray","Old Palace","Eski Saray",
"The first Ottoman palace in the city, built soon after the conquest, before the New Palace (Topkapı). Women of earlier reigns were often sent to live there.",
"Fetihten kısa süre sonra, Yeni Saray'dan (Topkapı) önce yapılan ilk saray. Önceki saltanatın kadınları çoğunlukla buraya gönderilirdi.","saray harem fetih valide")
A('babihumayun','place',"Imperial Gate","Bâb-ı Hümâyun","Imperial Gate","Bâb-ı Hümâyun|Saltanat Kapısı",
"The monumental first gate of the palace, beside Hagia Sophia, dated 1478. It once carried a pavilion above, lost to fire and damage in the 19th century.",
"Sarayın Ayasofya yanındaki anıtsal ilk kapısı; 1478 tarihlidir. Üstündeki köşk 19. yüzyılda yangın ve hasarla yok oldu.","avlu1 surisultani mehmed2")
A('ayairini','place',"Hagia Irene","Aya İrini","Hagia Irene","Aya İrini",
"A Byzantine church inside the palace walls. The Ottomans used it as an arsenal, and the first museum collection was arranged here in the 19th century.",
"Saray surları içinde kalan Bizans kilisesi. Osmanlılar cephanelik olarak kullandı; 19. yüzyılda ilk müze koleksiyonu burada düzenlendi.","avlu1 muze fetih")
A('darphane','institution',"Imperial Mint","Darphane","Imperial Mint","Darphane",
"The place where the state struck its coins, in the First Courtyard.","Devletin sikke bastığı yer; Birinci Avlu'dadır.","avlu1 hazine")
A('firin','institution',"Imperial Bakery","Has Fırın","Imperial Bakery|palace bakeries","Has Fırın|saray fırınları",
"The ovens where the palace bread was baked.","Sarayın ekmeğinin pişirildiği fırınlar.","avlu1 matbah")
A('cinili','place',"Tiled Pavilion","Çinili Köşk","Tiled Pavilion","Çinili Köşk",
"A pavilion built for Mehmed II in 1472, in the outer gardens. It is one of the oldest buildings of the palace and is known for its tile decoration.",
"Fatih için 1472'de dış bahçede yapılan köşk. Sarayın en eski yapılarındandır ve çini süslemesiyle tanınır.","mehmed2 cini kosk")

# ---- government
A('divan','institution',"Imperial Council","Divan-ı Hümâyun","Imperial Council|Divan","Divan-ı Hümâyûn|Divan-ı Hümâyun|Divan",
"The highest council of the state. It met under the domes in the Second Courtyard, led by the grand vizier, to deal with state affairs and petitions. The sultan could listen from a latticed window above.",
"Devletin en yüksek kurulu. İkinci Avlu'daki kubbeli dairede sadrazam başkanlığında toplanır, devlet işlerini ve dilekçeleri görüşürdü. Padişah yukarıdaki kafesli pencereden dinleyebilirdi.",
"sadrazam adalet ulufe arz avlu2",[10,11,12])
A('sadrazam','person',"Grand Vizier","Sadrazam","grand vizier|Grand Vizier","Sadrazam|Vezîriâzam",
"The sultan's chief minister and absolute deputy. He led the Imperial Council and reported to the sultan in the Audience Chamber or in writing.",
"Padişahın başveziri ve mutlak vekili. Divan'a başkanlık eder, padişaha Arz Odası'nda veya yazıyla bilgi sunardı.","divan arz",[10,11,47])
A('adalet','concept',"Justice and the latticed window","Adalet ve kafesli pencere","Tower of Justice","Adalet Kulesi|Adalet Kasrı",
"The Tower of Justice rises above the Council hall. The window below it let the sultan follow the meetings unseen, so that ministers could never know whether he was listening. The tower stands for his watch over justice.",
"Adalet Kulesi, Divan binasının üzerinde yükselir. Altındaki pencere padişahın görüşmeleri görünmeden izlemesini sağlardı; vezirler dinlenip dinlenmediklerini bilemezdi. Kule, padişahın adaleti gözetmesini simgeler.","divan avlu2",[12])
A('ulufe','concept',"Pay day (ulufe)","Ulufe","pay day|ulufe","ulufe",
"The salary of the Janissaries and other salaried troops, paid every three months. Its distribution in the Second Courtyard was a great ceremony, often timed to impress foreign ambassadors.",
"Yeniçeriler ve diğer maaşlı askerlere üç ayda bir verilen ücret. İkinci Avlu'daki dağıtımı büyük bir törendi; çoğu kez yabancı elçilerin ziyaretine denk getirilirdi.","yeniceri avlu2 hazine elci",[9])
A('yeniceri','institution',"Janissaries","Yeniçeriler","Janissaries|Janissary","Yeniçeri|Yeniçeriler",
"The sultan's salaried infantry. Their silence and order in the Second Courtyard on ceremony days struck visitors, and their revolts could shake the throne.",
"Padişahın maaşlı yaya askerleri. Tören günlerinde İkinci Avlu'daki sessiz düzenleri ziyaretçileri etkilerdi; ayaklanmaları tahtı sarsabilirdi.","ulufe devsirme mahmud2")
A('elci','concept',"Receiving ambassadors","Elçi kabulü","ambassadors|ambassador","elçi|elçiler|elçileri",
"Foreign ambassadors were usually received on pay day: they dined with the viziers, were dressed in robes of honour and were then led through the Gate of Felicity to the Audience Chamber.",
"Yabancı elçiler çoğunlukla ulufe günü kabul edilirdi: vezirlerle yemek yer, hil'at giyer, sonra Bâbüssaâde'den geçirilip Arz Odası'na götürülürdü.","arz ulufe divan",[47,8])
A('arz','place',"Audience Chamber","Arz Odası","Audience Chamber","Arz Odası",
"The throne room just behind the Gate of Felicity, where the sultan received officials and ambassadors.",
"Bâbüssaâde'nin hemen ardındaki taht odası; padişah devlet büyüklerini ve elçileri burada kabul ederdi.","sadrazam elci avlu3",[47])
A('alay','concept',"Processions and ceremonies","Alaylar ve törenler","processions","alay|bayram töreni",
"Court life was shaped by ceremony: processions through the First Courtyard, the accession of a new sultan and the holiday greetings before the Gate of Felicity.",
"Saray hayatı törenlerle biçimlenirdi: Birinci Avlu'dan geçen alaylar, yeni padişahın cülusu ve Bâbüssaâde önündeki bayramlaşma.","avlu1 avlu2",[8])

# ---- Enderun and service corps
A('enderun','institution',"Enderun (palace school)","Enderun","Enderun|Enderun school|palace school","Enderun|Enderun Mektebi",
"The inner service of the palace and its school, where chosen boys were trained to be officers and officials. They rose through chambers: the Small and Great Rooms, the Falconers', the Campaigners', the Pantry, the Treasury and finally the Privy Chamber. Lessons included religion, languages, riding, archery and the arts.",
"Seçilen çocukların subay ve yönetici olarak yetiştirildiği saray iç hizmeti ve okulu. Odalar arasında yükselirlerdi: Küçük ve Büyük Oda, Doğancı, Seferli, Kiler, Hazine ve son olarak Has Oda. Din, dil, binicilik, okçuluk ve sanat eğitimi görürlerdi.",
"devsirme icoglan seferli kiler hazinekogus hasoda kapiagasi",[27,29,31,34,35,40])
A('devsirme','concept',"Devshirme","Devşirme","devshirme","devşirme",
"The levy of Christian boys, who were converted to Islam and trained for the army or the palace. The most promising entered the Enderun.",
"Hristiyan ailelerden alınan çocukların Müslüman edilip ordu veya saray için yetiştirilmesi. En yetenekliler Enderun'a alınırdı.","enderun yeniceri sinan davud")
A('icoglan','person',"Pages (iç oğlanı)","İç oğlanları","pages","iç oğlanı|iç oğlanları|içoğlanı",
"The boys and young men of the Enderun, who served the sultan while they were being educated.",
"Enderun'da eğitim görürken padişaha hizmet eden genç erkekler.","enderun devsirme")
A('seferli','institution',"Campaigners' Chamber","Seferli Koğuşu","Campaigners' Dormitory|Campaigners' Chamber","Seferli Koğuşu|Seferli Odası",
"An Enderun chamber founded under Murad IV in 1635. It first looked after the laundry and later became known for musicians, poets and artists.",
"IV. Murad döneminde 1635'te kurulan Enderun koğuşu. Önce çamaşır işlerine baktı; sonraları müzisyen, şair ve sanatçılarıyla tanındı.","enderun murad4",[31])
A('kiler','institution',"Pantry Chamber","Kiler Koğuşu","Pantry Dormitory|Pantry Chamber","Kilerli Koğuşu|Kiler Odası",
"The Enderun chamber whose pages served the sultan's table and looked after the royal pantry.",
"İç oğlanları padişahın sofra hizmetini gören ve saray kilerine bakan Enderun koğuşu.","enderun matbah",[34])
A('hazinekogus','institution',"Treasury Chamber","Hazine Koğuşu","Treasury Chamber|Treasurers' Dormitory","Hazine Koğuşu|Hazine Odası|Hazinedar Koğuşu",
"The Enderun chamber responsible for guarding the treasury.","Hazinenin korunmasından sorumlu Enderun koğuşu.","enderun hazine",[35])
A('hasoda','institution',"Privy Chamber","Has Oda","Privy Chamber","Has Oda|Hırka-i Saâdet Dairesi|Hırka-i Saadet",
"Both a building and the highest rank of the Enderun. It was founded under Mehmed II as the sultan's own apartment; its members attended him closely and later cared for the Sacred Relics.",
"Hem bir yapı hem Enderun'un en yüksek derecesi. Fatih döneminde padişahın özel dairesi olarak kuruldu; mensupları padişaha yakın hizmet eder, sonraları Mukaddes Emanetler'e bakardı.","enderun kutsal selim1 mehmed2",[37,38,40,42])
A('hazine','institution',"The treasuries","Hazineler","Treasury|treasury","Hazine|İç Hazine",
"The palace kept more than one treasury: the Outer Treasury of the state in the Second Courtyard, and the sultan's own Inner Treasury, housed in the Conqueror's Pavilion.",
"Sarayda birden çok hazine vardı: İkinci Avlu'daki devlete ait Dış Hazine ve Fatih Köşkü'nde saklanan, padişaha ait İç Hazine.","ulufe kasikci hancer",[9,33,108])
A('kapiagasi','person',"Chief White Eunuch","Bâbüssaâde Ağası","Chief White Eunuch|white eunuchs","Bâbüssaâde Ağası|Kapıağası|ak ağalar|akağalar",
"The head of the white eunuchs, who guarded the Gate of Felicity and supervised the inner palace. In the late 16th century he lost much of his power to the Chief Black Eunuch.",
"Bâbüssaâde'yi bekleyen ve iç sarayı gözeten ak ağaların başı. 16. yüzyılın sonunda yetkisinin büyük bölümünü Dârüssaâde Ağası'na bıraktı.","enderun kizlar",[2,8,26])
A('halberdier','institution',"Halberdiers with Tresses","Zülüflü Baltacılar","Halberdiers|Halberdier","Zülüflü Baltacılar|Baltacılar",
"A service corps that carried wood into the palace and did heavy work, including for the Harem. The long tresses hanging from their caps gave them their name and kept their eyes from wandering.",
"Saraya odun taşıyan ve Harem dahil ağır işleri gören hizmet ocağı. Külahlarından sarkan zülüfler hem adlarını verdi hem de gözlerinin sağa sola kaymasını engellerdi.","avlu2 harem",[14,15,16,17,18,19])
A('ahir','institution',"Royal stables","Has Ahır","Royal Stables|Master of the Horse","Has Ahır|Has Ahırlar|İmrahor",
"The stables for the sultan's finest horses and those of his close attendants, headed by the Master of the Horse. The treasury of jewelled harness lay nearby.",
"Padişahın en seçkin atlarının ve yakın hizmetlilerinin atlarının ahırı; başında İmrahor bulunurdu. Mücevherli koşum takımlarının hazinesi yakınındadır.","avlu2 besir",[21,22,23])
A('matbah','institution',"Palace kitchens","Matbah-ı Âmire","Palace Kitchens|palace kitchens|Confectionery","saray mutfakları|Matbah-ı Âmire|Mutfaklar|Helvahane",
"The great kitchens that fed the palace and the Imperial Council, with a separate confectionery for sweets and remedies. Sinan rebuilt them after the fire of 1574.",
"Sarayı ve Divan'ı doyuran büyük mutfaklar; tatlı ve macunlar için ayrı bir Helvahane vardı. 1574 yangınından sonra Mimar Sinan yeniledi.","sinan yangin1574 avlu2 kiler",[4,5,6,7])
A('su','concept',"Water in the palace","Sarayda su","water wheel|water tower","su dolabı|su terazisi",
"The palace on its hill needed water raised and regulated: wells, cisterns and a water wheel supplied it, and water towers kept the pressure even.",
"Tepedeki saraya suyun çıkarılıp düzenlenmesi gerekirdi: kuyular, sarnıçlar ve su dolabı suyu sağlar, su terazileri basıncı dengelerdi.","hamam",[3])

# ---- Harem people
A('haseki','person',"Haseki","Haseki","Haseki","Haseki",
"A title for the sultan's favoured consort, especially one who had borne him a child. It carried high rank and income in the 16th and 17th centuries.",
"Padişahın, özellikle çocuk doğurmuş gözde eşine verilen unvan. 16. ve 17. yüzyılda yüksek derece ve gelir sağlardı.","hurrem kadinefendi valide harem",[106])
A('kadinefendi','person',"Consorts (kadınefendi)","Kadınefendi","consorts|Consorts' Apartments","Kadınefendi|kadınefendiler",
"The senior consorts of the sultan, ranked among themselves. They had their own apartments and attendants.",
"Padişahın kendi aralarında sıralanan kıdemli eşleri; kendi daireleri ve hizmetlileri vardı.","haseki ikbal harem",[79])
A('ikbal','person',"İkbal","İkbal","ikbal","ikbal|ikballer|gözde",
"A woman favoured by the sultan, ranking below the consorts.","Padişahın ilgisini kazanmış, kadınefendilerden sonra gelen kadın.","kadinefendi cariye harem")
A('cariye','person',"Women of the household (cariye)","Cariyeler","concubines|Concubines' Dormitory","cariye|cariyeler|cariyelerin",
"Enslaved women brought into the Harem, where they were taught Islam, manners, handicrafts and sometimes music. Most served in the household; only a few became the sultan's partners. Many later left the palace and married.",
"Hareme getirilen köle kadınlar; din, adap, el işi ve kimi zaman musiki öğrenirlerdi. Çoğu hane hizmetinde çalışır, pek azı padişahın eşi olurdu. Birçoğu sonradan saraydan çıkıp evlenirdi.","usta harem ikbal",[73,74,77,81,83])
A('usta','person',"Mistresses and kalfas","Usta ve kalfalar","Treasurer Mistress|kalfa","usta|kalfa|Hazinedar Usta",
"Senior women who ran the Harem's services and trained newcomers. The Treasurer Mistress was among the highest of them.",
"Haremin işlerini yürüten ve yeni gelenleri yetiştiren kıdemli kadınlar. Hazinedar Usta en yükseklerindendi.","cariye valide",[87,80])
A('sehzade','person',"Princes (şehzade)","Şehzadeler","princes|Princes' School","şehzade|şehzadeler|Şehzade Mektebi",
"The sultan's sons. They were taught in the palace; from the end of the 16th century they increasingly spent their lives in guarded apartments instead of governing provinces.",
"Padişahın oğulları. Sarayda eğitim alırlardı; 16. yüzyılın sonundan itibaren sancağa çıkmak yerine giderek daha çok sarayda korunan dairelerde yaşadılar.","harem sunnet",[67,50])
A('karaaga','person',"Black eunuchs","Karaağalar","black eunuchs|Black Eunuchs","Karaağalar|siyahi ağalar|Harem ağaları",
"Enslaved eunuchs from Africa who guarded the Harem and its gates and handled its dealings with the outside. They lived in a courtyard of their own and rose through ranks.",
"Haremi ve kapılarını bekleyen, dışarıyla işlerini yürüten Afrika kökenli hadım köleler. Kendi taşlıklarında yaşar, dereceler hâlinde yükselirlerdi.","kizlar harem",[13,61,63,64,65,66])
A('sunnet','concept',"Circumcision festivals","Sünnet düğünleri","Circumcision Room|circumcision","sünnet düğünü|Sünnet Odası|sünnet töreni",
"The circumcision of the princes was celebrated with some of the most splendid festivals of the court, recorded in illustrated festival books.",
"Şehzadelerin sünneti, sarayın en gösterişli şenlikleriyle kutlanır ve resimli surnamelere geçirilirdi.","sehzade alay",[50])

# ---- things, building types, art
A('kutsal','concept',"Sacred Relics","Mukaddes Emanetler","Sacred Relics|Holy Mantle","Mukaddes Emanetler|kutsal emanetler",
"Relics associated with the Prophet Muhammad and early Islam, including his mantle. Many came to the palace after Selim I's conquest of Egypt; they are kept in the Privy Chamber. Today the exhibition in the Privy Chamber apartment shows about three hundred objects, among them the casket of the Holy Mantle, letters and other items attributed to the Prophet, swords of the caliphs, objects from the Kaaba and items attributed to earlier prophets.",
"Hz. Muhammed ve erken İslam ile ilişkilendirilen emanetler; Hırka-i Saâdet de bunlardandır. Birçoğu Yavuz Sultan Selim'in Mısır'ı fethinden sonra saraya geldi; Has Oda'da korunur. Bugün Has Oda dairesindeki sergide yaklaşık üç yüz eser gösterilir: Hırka-i Saâdet'in muhafazası, Hz. Peygamber'e atfedilen mektuplar ve eşyalar, halifelerin kılıçları, Kâbe ile ilgili eserler ve önceki peygamberlere atfedilen eşyalar.","selim1 hasoda",[37,39,40])
A('kosk','concept',"Pavilion (köşk)","Köşk","pavilion|pavilions|Pavilion","köşk|köşkler|Köşkü",
"A small, often domed building for rest and view, open to the garden through many windows. The palace's pavilions are among the best examples of this kind of Ottoman architecture.",
"Dinlenme ve manzara için yapılan, çoğu kubbeli, bol pencereyle bahçeye açılan küçük yapı. Sarayın köşkleri bu Osmanlı mimarisinin en seçkin örneklerindendir.","avlu4 cini",[49,52,53,57,98,99])
A('hamam','concept',"Bath (hamam)","Hamam","bath|Bath|hamam","hamam|Hamamı",
"A bath with a changing room, a warm room and a hot room, heated from a furnace (külhan) below. Many groups in the palace had their own bath.",
"Soyunmalık, ılıklık ve sıcaklıktan oluşan, alttaki külhandan ısıtılan yıkanma yapısı. Sarayda pek çok topluluğun kendi hamamı vardı.","su",[5,18,28,32,61,70,74,92,93])
A('mescit','concept',"Prayer room (mescit)","Mescit","mosque|Mosque|prayer room","mescit|Mescidi|cami",
"A small place of prayer. Each community in the palace — cooks, halberdiers, eunuchs, pages — had one close to where it lived and worked.",
"Küçük ibadet yeri. Saraydaki her topluluğun — aşçılar, baltacılar, ağalar, iç oğlanları — yaşadığı ve çalıştığı yere yakın bir mescidi vardı.","",[4,16,23,39,43,45,56,63])
A('cini','concept',"Tiles (çini)","Çini","tiles|tile|İznik","çini|çiniler|İznik",
"Glazed, painted tiles that cover many walls of the palace. İznik workshops made the finest of them in the 16th century; later panels often came from Kütahya and Tekfur Sarayı.",
"Sarayın pek çok duvarını kaplayan sırlı, boyalı levhalar. En seçkinlerini 16. yüzyılda İznik atölyeleri üretti; sonraki panolar çoğu kez Kütahya ve Tekfur Sarayı işidir.","iznik",[14,40,52,64,101])
A('kutuphane','concept',"Palace libraries","Saray kütüphaneleri","Library|library","kütüphane|Kütüphanesi",
"Books were kept in several places in the palace. Ahmed III built a library of its own in the Third Courtyard, and pavilions and mosques also housed collections.",
"Sarayda kitaplar çeşitli yerlerde tutulurdu. III. Ahmed Üçüncü Avlu'ya ayrı bir kütüphane yaptırdı; köşk ve mescitlerde de koleksiyonlar vardı.","ahmed3",[46,43,49,52])

# ---- events
A('fetih','event',"Conquest of Istanbul (1453)","İstanbul'un Fethi (1453)","conquest of Constantinople","İstanbul'un fethi|fetih",
"On 29 May 1453 Mehmed II took Constantinople and made it the capital. The palace was part of the rebuilding of the city that followed.",
"29 Mayıs 1453'te II. Mehmed İstanbul'u aldı ve başkent yaptı. Saray, ardından gelen şehrin yeniden imarının parçasıdır.","mehmed2 saray eskisaray")
A('yangin1574','event',"Fire of 1574","1574 yangını","fire of 1574","1574 yangını",
"A great fire in the kitchens; Sinan rebuilt them afterwards.","Mutfaklarda çıkan büyük yangın; ardından Mimar Sinan mutfakları yeniden yaptı.","matbah sinan",[6])
A('yangin1665','event',"Great Harem fire (1665)","1665 Harem yangını","fire of 1665","1665 yangını",
"A fire that badly damaged the Harem and nearby buildings. Much of what stands there today dates from the rebuilding under Mehmed IV.",
"Haremi ve çevresini ağır biçimde yakan yangın. Bugün görülenlerin büyük bölümü IV. Mehmed dönemindeki yeniden yapımdandır.","harem mehmed4",[13,60,63,68,103,104])
A('revansefer','event',"Revan and Baghdad campaigns","Revan ve Bağdat seferleri","Revan|Baghdad","Revan seferi|Bağdat",
"Murad IV led campaigns against the Safavids, taking Revan (Yerevan) in 1635 and Baghdad in 1638. A pavilion in the Fourth Courtyard commemorates each.",
"IV. Murad Safevîler üzerine seferlerinde 1635'te Revan'ı, 1638'de Bağdat'ı aldı. Dördüncü Avlu'daki iki köşk bu zaferlerin anısıdır.","murad4 kosk avlu4",[49,52])
A('lale','event',"Tulip Period","Lale Devri","Tulip Period","Lale Devri",
"The name later given to the years 1718–1730, a time of gardens, festivities and new tastes under Ahmed III. It ended with the revolt of 1730.",
"III. Ahmed döneminde bahçe, eğlence ve yeni zevklerle anılan 1718–1730 yıllarına sonradan verilen ad. 1730 ayaklanmasıyla sona erdi.","ahmed3 patrona avlu4",[46])
A('patrona','event',"Revolt of 1730","Patrona Halil İsyanı","Patrona Halil|revolt of 1730","Patrona Halil|1730 ayaklanması",
"A rising in Istanbul that removed Ahmed III from the throne. Its leader, Patrona Halil, was later killed in the palace.",
"III. Ahmed'in tahttan inmesine yol açan İstanbul ayaklanması. Lideri Patrona Halil sonradan sarayda öldürüldü.","ahmed3 mahmud1 lale",[49])
A('dolmabahce','event',"Move to Dolmabahçe","Dolmabahçe'ye taşınma","Dolmabahçe","Dolmabahçe",
"In the mid-19th century Abdulmejid moved the court to Dolmabahçe Palace on the Bosphorus. Topkapı kept the relics and treasuries and some ceremonies.",
"19. yüzyılın ortasında Abdülmecid sarayı Boğaz kıyısındaki Dolmabahçe'ye taşıdı. Emanetler, hazineler ve bazı törenler Topkapı'da kaldı.","abdulmejid saray")
A('muze','event',"From palace to museum","Saraydan müzeye","museum","müze",
"In 1924, shortly after the Republic was founded, Topkapı became a museum.","Cumhuriyet'in kuruluşundan kısa süre sonra, 1924'te Topkapı müzeye dönüştürüldü.","saray ayairini dolmabahce")

# ---- extra paragraphs and new articles (kay/ansik_ek.py + ansik_p1..p4.py; not narrated)
import ansik_ek
for _n in ansik_ek.NEW: A(*_n)
for _a in ART: _a['xx']=ansik_ek.EK.get(_a['id'],[])
