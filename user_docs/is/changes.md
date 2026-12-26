# Hvað er nýtt í NVDA


## 2025.4

Liblouis, Unicode CLDR og eSpeak NG hafa verið uppfærð.

### Öryggislagfæringar

Vinsamlegast tilkynnið öryggisvandamál á ábyrgan hátt í samræmi við [öryggisstefnu](https://github.com/nvaccess/nvda/blob/master/security.md) NVDA.

* Python var uppfært í 3.11.18. ([python-build-standalone](https://github.com/astral-sh/python-build-standalone))
* cryptography var uppfært í 48.0.1. ([GHSA-537c-gmf6-5ccf](https://github.com/advisories/GHSA-537c-gmf6-5ccf), [GHSA-m959-cc7f-wv43](https://github.com/advisories/GHSA-m959-cc7f-wv43), [GHSA-r6ph-v2qm-q3c2](https://github.com/advisories/GHSA-r6ph-v2qm-q3c2))
* Requests var uppfært í 2.34.2. ([GHSA-9hjg-9r4m-mvj7](https://github.com/advisories/GHSA-9hjg-9r4m-mvj7), [GHSA-gc5v-m9x4-r6x2](https://github.com/advisories/GHSA-gc5v-m9x4-r6x2))
* urllib3 var uppfært í 2.8.1. ([GHSA-2xpw-w6gg-jr37](https://github.com/advisories/GHSA-2xpw-w6gg-jr37), [GHSA-38jv-5279-wg99](https://github.com/advisories/GHSA-38jv-5279-wg99), [GHSA-8988-9cw3-xx77](https://github.com/advisories/GHSA-8988-9cw3-xx77), [GHSA-gm62-xv2j-4w53](https://github.com/advisories/GHSA-gm62-xv2j-4w53), [GHSA-qccp-gfcp-xxvc](https://github.com/advisories/GHSA-qccp-gfcp-xxvc), [GHSA-vxq7-64xx-v4gw](https://github.com/advisories/GHSA-vxq7-64xx-v4gw))
* idna var uppfært í 3.22. ([GHSA-65pc-fj4g-8rjx](https://github.com/advisories/GHSA-65pc-fj4g-8rjx))
* lxml var uppfært í 6.1.3. ([GHSA-vfmq-68hx-4jfw](https://github.com/advisories/GHSA-vfmq-68hx-4jfw))
* PyMdown Extensions var uppfært í 11.0.1. ([GHSA-62q4-447f-wv8h](https://github.com/advisories/GHSA-62q4-447f-wv8h), [GHSA-9xwg-3r6f-jcx2](https://github.com/advisories/GHSA-9xwg-3r6f-jcx2), [GHSA-gm37-52c6-37mw](https://github.com/advisories/GHSA-gm37-52c6-37mw))

### Breytingar

* Uppfærslur á íhlutum:
  * Liblouis var uppfært í [3.40.0](https://github.com/liblouis/liblouis/releases/tag/v3.40.0). (#21243, @LeonarddeR)
    * Nýjum töflum bætt við fyrir kirgisísku og fyrir úkraínsku með evrópskum bókstöfum.
    * Nýjum töflum bætt við fyrir elfdælsku, samísku, maórísku, nýsjálenskt samræmt enskt blindraletur og haítískt kreól, norskri töflu fyrir spænskan texta og fleiri sænskum 6 og 8 punkta afbrigðum.
    * Nýjum ítölskum og eistneskum 6 punkta töflum bætt við.
    * Japönsku (Rokuten Kanji) blindraletri, óstyttu makedónsku blindraletri og ensku stigi 3 bætt við.
  * eSpeak NG var uppfært í [commit `c6c19ba85`](https://github.com/nvaccess/espeak-ng/commit/c6c19ba855410c788a0afbd9b517b9ae66f19986).
    * Stuðningi við lígúrísku og abkasísku bætt við.
  * CLDR var uppfært í 48.2. (#20234, @OzancanKaratas)

### Breytingar fyrir forritara

Sjá [leiðbeiningar fyrir forritara](https://download.nvaccess.org/documentation/developerGuide.html#API) til að fá upplýsingar um úreldingu og fjarlægingu á API í NVDA.

* Uppfærslur á íhlutum:
  * wxPython í 4.2.5.
  * comtypes í 1.4.16. (#20707)
  * py2exe í 0.14.2.0. (#20707, #20260, @LeonarddeR)
  * certifi í 2026.11.20.
  * url-normalize í 3.0.1.
  * pycaw í 20260927.
  * nh3 í 0.3.7.
  * typing-extensions í 4.16.0.
  * markdown í 3.11.2.
  * crowdin-api-client í 1.30.0.
  * scons í 4.11.1.
  * setuptools í 84.2.1.
  * robotframework í 7.5.
  * unittest-xml-reporting í 4.0.0. (#20707)
  * uv í 0.13.9.
  * pre-commit í 4.7.0.
  * LicenseCheck í 2025.1 (#18728, @bramd)
  * Configobj í commit `9c8a0a80` (#19196)
  * IAccessible2 í commit `c9ae003` (#19196)
  * Sonic í commit `b93885d`
  * WAI-ARIA Authoring Practices Guide í commit `84b921a0` (#19196)
  * Windows Implementation Libraries (WIL) í commit `7cf4193` (#19196)

## 2025.3.4

Þessi útgáfa lagar öryggisvandamál.

### Öryggislagfæringar

Vinsamlegast tilkynnið öryggisvandamál á ábyrgan hátt í samræmi við [öryggisstefnu](https://github.com/nvaccess/nvda/blob/master/security.md) NVDA.

* Komið var í veg fyrir að lykill að fjaraðgangi leki. (#21037, [GHSA-prj7-9c78-744j](https://github.com/nvaccess/nvda/security/advisories/GHSA-prj7-9c78-744j))
* certifi var uppfært í 2026.10.23. ([GHSA-3j65-46c5-4grp](https://github.com/nvaccess/nvda/security/advisories/GHSA-3j65-46c5-4grp))
* Of stór skilaboð geta ekki lengur hindrað fjaraðgang. ([GHSA-v99h-jr79-r5cr](https://github.com/nvaccess/nvda/security/advisories/GHSA-v99h-jr79-r5cr), @Cem-Kaya)
* Viðkvæmar upplýsingar verða ekki eftir á punktaletursskjánum við lokun eða endurræsingu. ([GHSA-qhjv-3xf4-9c66](https://github.com/nvaccess/nvda/security/advisories/GHSA-qhjv-3xf4-9c66))
* Komið var í veg fyrir tengingar við ótrausta fjaraðgangsþjóna. ([GHSA-m268-mc77-j2cr](https://github.com/nvaccess/nvda/security/advisories/GHSA-m268-mc77-j2cr))
* Ef skjátjaldið er virkt í báðum stillingum birtist skjárinn ekki lengur í smástund þegar stillingar eru endurheimtar eða endurstilltar. (#21163)

### Breytingar

* Þegar NVDA ESR er ræst á kerfi sem uppfyllir kröfur NVDA 2026.1 spyr það hvort halda eigi áfram og býðst til að opna niðurhalssíðu opinberu útgáfunnar.

### Villulagfæringar

* NVDA ESR auðkennir sig gagnvart viðbótum og viðbótaversluninni (Add-on Store) sem NVDA 2025.3.3. Þetta lagfærir villu þar sem viðbótaverslunin gat ekki hlaðið samhæfðum viðbótum.

## 2013.1

Það sem ber hæst í þessari útgáfu er meðal annars eðlislægara og samhæfðara snið á fartölvu lyklaborðs haminum; grunn stuðningur við Microsoft Powerpoint; stuðningur við lengri lýsingar á efni í vöfrum; og stuðningur við inntak punktaleturs í punktaletursskjáum sem eru með innbyggt punktaleturs lyklaborð

### Mikilvægt

### Nýtt útlitssnið á fartölvu lyklaborðs ham

Fartölvu lyklaborðssniðið hefur verið endurhannað frá grunni til að gera það eðlislægara í notkun.
Nýja sniðið notar örvalyklana í samstarfi með NVDA lyklinum og öðrum aðgerðalyklum til að framkvæma vissar skipanir.

Vinsamlegast hafið í huga eftirfarandi breytingar á eftirfarandi skipunum:

| Nafn |Lykill|
|---|---|
|Lesa allt |NVDA+a|
|Lesa núverandi línu |NVDA+l|
|Lesa valinn texta |NVDA+shift+s|
|Tilkynna stöðurein |NVDA+shift+end|

Til viðbótar við þetta þá hafa breytingar einnig verið gerðar á hlutvöfrun, texta skoðun, músarsmell og talgervla stillingum.
Vinsamlegast lesið [Commands Quick Reference](keyCommands.html) skjalið til að fá upplýsingar um nýju flýtilyklana.

### Nýjir Eiginleikar

* Grunn stuðningur við endurskoðun og lestur á Microsoft Powerpoint glærum. (#501)
* Grunn stuðningur við endurskoðun og lestur skilaboða í Lotus Notes 8.5. (#543)
* Stuðningur við sjálfvirka skiptingu á tungumálum þegar unnið er í Microsoft Word. (#2047) 
* Þegar unnið er í vafraham með MSHTML (sb. Internet Explorer) og Gecko (sb. Firefox), þá mun tilvist lengri lýsinga nú vera tilkynnt. Einnig er hægt að opna lengri lýsinguna í sér glugga með því að styðja á NVDA+d. (#809)
* Tilkynningar í Internet Explorer 9 og nýrri útgáfum eru nú lesnar (sb. niðurhal á skrám og hindrun á birtingu efnis, eins og sprettiglugga). (#2343)
* Sjálfvirk tilkynning á fyrirsögnum raða og dálka er nú studd þegar unnið er í vafraham með skjöl í Internet Explorer eða öðrum MSHTML stjórntækjum. (#778)
* Nýtt tungumál: Aragóníska
* Nýjar blindraleturs töflur: Danska stig 2, Kóreska stig 1. (#2737)
* Stuðningur fyrir blindraletursskjái sem tengjast með Blátönn á tölvu sem keyrir Bluetooth Stack for Windows by Toshiba. (#2419)
* Stuðningur við val á tengjum þegar unnið er með Freedom Scientific skjái (Sjálfvirkt, USB eða Blátönn).
* Stuðningur við BrailleNote seríuna af notetakers frá Humanware, þegar þeir eru notaðir sem blindraletursskjáir fyrir skjálesarann. (#2012)
* Stuðningur við eldri módel af Papenmeier BRAILLEX blindraletursskjáum. (#2679)
* Stuðningur við innslátt tölvu-blindraleturs á blindraletursskjám sem innihalda innbyggð lyklaborð. (#808)
* Nýjar lyklaborðs stillingar sem gera kleift að velja um hvort NVDA eigi að trufla lestur með innslegnum bókstöfum eða þegar stutt er á færslulykilinn. (#698)
* Stuðningur við nokkra vafra sem byggja á Google Chrome: Rockmelt, Blackhawk, Comodo Dragon og SRWare Iron. (#2236, #2813, #2814, #2815)

### Breytingar

* Uppfærsla á liblouis blindraleturs þýðanda upp í 2.5.2. (#2737)
* Fartölvu lyklaborðs viðmótið hefur verið endurhannað til að gera það eðlislægara í notkun. (#804)

### Lagaðar Villur

* Flýtilyklarnir til að fara í fyrri eða næstu skilstiku í Vafraham virka núna í Internet Explorer og öðrum MSHTML stjórntækjum. (#2781)
* Ef NVDA skiptir aftur yfir í eSpeak eða Ekkert tal vegna þess að talgervillinn sem átti að nota ræsti sér ekki, þá er stillingunni nú breytt þannig að þegar NVDA er ræst aftur þá mun forritið á nýjan leik reyna að ræsa sama talgervli. (#2589)
* Ef NVDA endurstillist yfir í stillinguna ekkert punktaletur, sökum þess að punktaletursskjárinn sem er í notkun virkar ekki þegar NVDA ræsist, þá er ekki lengur sjálfgefin stilling, ekkert punktaletur. Sem þýðir að í næsta skipti sem NVDA ræsist þá mun forritið aftur reyna að keyra upp rekilinn fyrir punktaletursskjáinn. (#2264) 
* Þegar í Vafraham í Mozilla Firefox forritum, þá munu uppfærslur á töflum nú skilgreinast rétt. Sem dæmi, í uppfærðum sellum, þá munu hnitmið raða og dálka nú vera rétt og vöfrun virkar sem skildi. (#2784)
* Þegar unnið er með Vafraham, í vöfrum, þá eru nú smellanlegir-grafískir/mynd hlutir nú skilgreindir rétt. (#2838)
* Eldri og nýrri útgáfur af SecureCRT eru nú studdar. (#2800)
* Fyrir inntaks aðferðir eins og Easy Dots IME í XP, þá er lestrarstrengurinn nú rétt tilkynntur.
* Uppástungulistinn fyrir Kínverskt Einfaldað Microsoft Pinyin inntak í Windows 7 er nú lesinn rétt þegar skipt er milli síða með ör til hægri og vinstri, og einnig þegar notaður er Heim lykillinn.
* Þegar sérsniðin tákna framburður er vistaður, þá er þróaði "geyma" reiturinn ekki lengur fjarlægður. (#2852)
* Þegar sjálfvirk uppfærslu leitun er afvirkjuð, þá þarf NVDA ekki lengur að vera endurræst til að breytingin taki gildi.
* Engin villa kemur upp í ræsingu NVDA lengur, þegar ekki er hægt að fjarlægja viðbót vegna þess að mappan sem hún er í er þegar í notkun af öðru forriti. (#2860)
* Flipa í valkosta skilaboðaglugga DropBox forritsins er nú hægt að skoða með Flatri skoðun.
* Ef inntaks tungumáli er breytt í annað en sjálfgefið, þá mun NVDA nú greina lyklainnslátt rétt fyrir skipanir og aðra inntaks hjálp.
* Fyrir tungumál eins og Þýsku þar sem + (plús) merkið er einn lykill á lyklaborðinu, þá er nú hægt að binda skipanir við merkið með því að nota orðið "plus". (#2898)
* Í Internet Explorer og öðrum MSHTML stjórntækjum þá eru tilvitnanir núna tilkynntar þar sem við á. (#2888)
* Reklarnir fyrir Humanware Brailliant BI/B seríuna af blindraletursskjám er nú hægt að velja þegar skjárinn er tengdur með Blátönn, þrátt fyrir að hann hafi aldrei verið tengdur með USB.
* Síun á atriðum í Vafrahams Eigindalistanum með stórum stöfum virkar nú sem skildi, líkt og síun á smáum bókstöfum. (#2951)
* Í Mozilla vöfrum þá er nú hægt að nota Vafraham þegar Flash efni er í fókus. (#2546)
* Þegar notaðar eru punktaleturs töflur með styttingum og framkvæmd er skipun um að lengja orðið sem er valið í tölvu-punktaletur, þá mun nú punktaleturs bendillinn vera staðsettur rétt, þegar hann er fyrir aftan orð sem er táknað með fleiri punktaleturs sellum (sd. hástafamerki, bókstafa merki, númera merki, osfrv.) (#2947)
* Textaval er nú birt rétt á punktaletursskjám í forritum eins og Microsoft Word 2003 eða Internet Explorer stjórntækjum þar sem hægt er að skrifa.
* Nú er aftur mögulegt að velja texta frá hægri til vinstri í Microsoft Word þegar punktaletur er virkt.
* NVDA tilkynnir nú multibyte stafi rétt í Scintilla ritunar stjórntækjum þegar þeir eru lesnir eða þeim eytt. (#2855)
* Uppsetning á NVDA mun nú virka þrátt fyrir að slóðin að notenda prófílnum innihalda tiltekna multibyte bókstafi. (#2729)
* Tilkynningar á hópum fyrir Listaskoðunar stjórntækin (SysListview32) í 64 bita forritum framkallar ekki lengur villu.
* Í vafraham í Mozilla forritum, þá er texta efni núna birt rétt á vefsíðum og ekki lengur birt sem endurskoðanlegt efni, eins og stundum kom fyrir. (#2959)
* Í IBM Lotus Symphony og OpenOffice þá mun skoðunarbendillinn færast sjálfkrafa með ritbendlinum, ef við á.
* Adobe Flash efni er núna aðgengilegt í Internet Explorer í Windows 8. (#2454)
* Lagaður stuðningur Blátannar stuðningur við Papenmeier Braillex Trio (#2995)
* Löguð villa þar sem ekki var hægt að nota ákveðnar Microsoft Speech API útgáfa 5 raddir, eins og Koba Speech raddir. (#2629)

