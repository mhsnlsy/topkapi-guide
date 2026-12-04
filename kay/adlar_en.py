# English display names for plan numbers 1..115, "English (Turkish original)" where useful. Pins use the part before " (".
N="""Gate of Salutation (Bâbüsselâm)
Chief Gatekeeper's Quarters (Kapıağası Dairesi)
Water Wheel Station (Dolap Ocağı)
Cooks' Mosque
Cooks' Bath
Palace Kitchens (Mutfaklar)
Confectionery (Helvahane)
Gate of Felicity (Bâbüssaâde)
Outer Treasury (Dış Hazine)
Grand Vizier's Room
Imperial Council (Divan-ı Hümâyûn)
Tower of Justice (Adalet Kulesi)
Cupboard Dome (Dolaplı Kubbe)
Halberdiers' Quarters (Zülüflü Baltacılar Ocağı)
Halberdiers' Dormitory
Halberdiers' Mosque
Halberdiers' Furnace
Halberdiers' Bath
Halberdiers' Staff Room
Shawl Quarters (Şal Dairesi)
Saddle Treasury (Raht Hazinesi)
Royal Stables (Has Ahırlar)
Beshir Agha Mosque
Funeral Gate (Cenaze Kapısı)
Mehterhane (Military Band House)
Chief White Eunuch's Quarters
Enderun School, Great Room
Enderun School Bath
Enderun School, Small Room
Sultan's Bath Furnace
Campaigners' Dormitory (Seferli Koğuşu)
Conqueror's Pavilion Bath
Conqueror's Pavilion (Treasury)
Pantry Dormitory (Kilerli Koğuşu)
Treasurers' Dormitory
Armourers' Dormitory
Arzhane (Petition House)
Fountain Hall (Şadırvanlı Sofa)
Privy Chamber Mosque
Privy Chamber (Holy Mantle)
Napkin Room (Destimâl Odası)
Privy Chamber Dormitory
Eunuchs' Mosque (Ağalar Mescidi)
Sultan's Loge (Hünkâr Mahfili)
Harem Women's Mosque
Library of Ahmed III
Audience Chamber (Arz Odası)
Aviary Gate (Kuşhane Kapısı)
Revan Pavilion
Circumcision Room (Sünnet Odası)
İftar Pavilion (İftariye Kameriyesi)
Baghdad Pavilion
Sofa Pavilion
Chief Physician's Room
Wardrobe Room (Esvab Odası)
Sofa Mosque
Mecidiye Pavilion
Gülhane Gate
Iron Gate (Demir Kapı)
Fountain Hall, Harem (Şadırvanlı Sofa)
Black Eunuchs' Bath
Great Mounting Block (Büyük Biniş)
Black Eunuchs' Mosque
Black Eunuchs' Courtyard
Black Eunuchs' Dormitory
Black Eunuchs' Latrines
Princes' School (Şehzade Mektebi)
Chief Black Eunuch's Hall
Chief Black Eunuch's Room
Chief Black Eunuch's Bath
Gate of the Curtain (Perde Kapısı)
Guard Post (Nöbet Yeri)
Concubines' Corridor
Concubines' Bath
Concubines' Kitchen and Pantry
Concubines' Latrines
Concubines' Dormitory
Stairs to the Lower Courtyard (Forty Steps)
Consorts' Apartments (Kadınefendi Daireleri)
Nurses' Apartment (Hemşireler Dairesi)
Concubines' Dormitory, lower
Woodshed (Odunluk)
Concubines' Hospital Bath
Latrines
Gate of the Shawl (Şal Kapısı)
Sultan's Mother's Kitchen
Treasurer Mistress's Apartment
Sultan's Mother's Hall
Sultan's Mother's Bedroom
Sultan's Mother's Prayer Room
Apartment of the Sultan's Mother, Entrance
Sultan's Mother's Bath
Sultan's Bath (Hünkâr Hamamı)
Abdulhamid I Apartment
Selim III Apartment
Osman III Apartment
Imperial Hall (Hünkâr Sofası)
Murad III Pavilion
Ahmed I Pavilion
Ahmed III Pavilion (Fruit Room)
Osman II Pavilion
Mehmed IV Pavilion
Hall with the Hearth (Ocaklı Sofa)
Fountain Hall (Çeşmeli Sofa)
Pertevniyal Valide Sultan Apartment
Haseki Apartments
Storeroom (Depo)
Harem Treasury
Passage of the Jinn Council (Cinlerin Meşveret Yeri)
Golden Way (Altın Yol)
Aviary Apartment
Aviary Kitchen
Mabeyn Apartment (Mabeyn-i Hümâyûn)
Great Pool (Büyük Havuz)
Lion House (Aslanhane)""".split('\n')
assert len(N)==115,len(N)
SEKE={"İkinci Avlu ve çevresi":"Second Courtyard and surroundings","Üçüncü Avlu (Enderun)":"Third Courtyard (Enderun)","Dördüncü Avlu":"Fourth Courtyard","Harem":"Harem"}
ETE=["ELEPHANT GARDEN","FIG GARDEN","TULIP GARDEN","BOX-TREE GARDEN","ENDERUN COURTYARD","COUNCIL SQUARE","PARADE SQUARE","FAVOURITES' COURTYARD","COURTYARD OF THE SULTAN'S MOTHER","CONCUBINES","HAREM GARDEN","OSMAN III TERRACE"]
BAN={29:"Imperial Gate (Bâb-ı Hümâyûn)",30:"Hagia Irene (Aya İrini)",31:"Imperial Mint (Darphane-i Âmire)",32:"Tiled Pavilion (Çinili Köşk)",33:"Imperial Bakery (Has Fırın)",34:"Water Tower (Su Terazisi)"}
