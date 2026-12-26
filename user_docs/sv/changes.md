# Vad är nytt i NVDA


## 2025.4

Liblouis, Unicode CLDR och eSpeak NG har uppdaterats.

### Säkerhetsfixar

Rapportera säkerhetsproblem på ett ansvarsfullt sätt enligt NVDA:s [säkerhetspolicy](https://github.com/nvaccess/nvda/blob/master/security.md).

* Python har uppdaterats till 3.11.18. ([python-build-standalone](https://github.com/astral-sh/python-build-standalone))
* cryptography har uppdaterats till 48.0.1. ([GHSA-537c-gmf6-5ccf](https://github.com/advisories/GHSA-537c-gmf6-5ccf), [GHSA-m959-cc7f-wv43](https://github.com/advisories/GHSA-m959-cc7f-wv43), [GHSA-r6ph-v2qm-q3c2](https://github.com/advisories/GHSA-r6ph-v2qm-q3c2))
* Requests har uppdaterats till 2.34.2. ([GHSA-9hjg-9r4m-mvj7](https://github.com/advisories/GHSA-9hjg-9r4m-mvj7), [GHSA-gc5v-m9x4-r6x2](https://github.com/advisories/GHSA-gc5v-m9x4-r6x2))
* urllib3 har uppdaterats till 2.8.1. ([GHSA-2xpw-w6gg-jr37](https://github.com/advisories/GHSA-2xpw-w6gg-jr37), [GHSA-38jv-5279-wg99](https://github.com/advisories/GHSA-38jv-5279-wg99), [GHSA-8988-9cw3-xx77](https://github.com/advisories/GHSA-8988-9cw3-xx77), [GHSA-gm62-xv2j-4w53](https://github.com/advisories/GHSA-gm62-xv2j-4w53), [GHSA-qccp-gfcp-xxvc](https://github.com/advisories/GHSA-qccp-gfcp-xxvc), [GHSA-vxq7-64xx-v4gw](https://github.com/advisories/GHSA-vxq7-64xx-v4gw))
* idna har uppdaterats till 3.22. ([GHSA-65pc-fj4g-8rjx](https://github.com/advisories/GHSA-65pc-fj4g-8rjx))
* lxml har uppdaterats till 6.1.3. ([GHSA-vfmq-68hx-4jfw](https://github.com/advisories/GHSA-vfmq-68hx-4jfw))
* PyMdown Extensions har uppdaterats till 11.0.1. ([GHSA-62q4-447f-wv8h](https://github.com/advisories/GHSA-62q4-447f-wv8h), [GHSA-9xwg-3r6f-jcx2](https://github.com/advisories/GHSA-9xwg-3r6f-jcx2), [GHSA-gm37-52c6-37mw](https://github.com/advisories/GHSA-gm37-52c6-37mw))

### Ändringar

* Komponentuppdateringar:
  * Liblouis har uppdaterats till [3.40.0](https://github.com/liblouis/liblouis/releases/tag/v3.40.0). (#21243, @LeonarddeR)
    * Nya tabeller har lagts till för kirgiziska och för ukrainska med europeiska bokstäver.
    * Nya tabeller har lagts till för älvdalska, samiska, maori, nyzeeländsk enhetlig engelsk punktskrift och haitisk kreol, en norsk tabell för spansk text samt ytterligare svenska varianter med 6 och 8 punkter.
    * Nya italienska och estniska 6-punktstabeller har lagts till.
    * Japansk punktskrift (Rokuten Kanji), makedonsk oförkortad punktskrift och engelska nivå 3 har lagts till.
  * eSpeak NG har uppdaterats till [commit `c6c19ba85`](https://github.com/nvaccess/espeak-ng/commit/c6c19ba855410c788a0afbd9b517b9ae66f19986).
    * Stöd för liguriska och abchaziska har lagts till.
  * CLDR har uppdaterats till 48.2. (#20234, @OzancanKaratas)

### Ändringar för utvecklare

Se [utvecklarguiden](https://download.nvaccess.org/documentation/developerGuide.html#API) för information om processen för utfasning och borttagning av NVDA:s API.

* Komponentuppdateringar:
  * wxPython till 4.2.5.
  * comtypes till 1.4.16. (#20707)
  * py2exe till 0.14.2.0. (#20707, #20260, @LeonarddeR)
  * certifi till 2026.11.20.
  * url-normalize till 3.0.1.
  * pycaw till 20260927.
  * nh3 till 0.3.7.
  * typing-extensions till 4.16.0.
  * markdown till 3.11.2.
  * crowdin-api-client till 1.30.0.
  * scons till 4.11.1.
  * setuptools till 84.2.1.
  * robotframework till 7.5.
  * unittest-xml-reporting till 4.0.0. (#20707)
  * uv till 0.13.9.
  * pre-commit till 4.7.0.
  * LicenseCheck till 2025.1 (#18728, @bramd)
  * Configobj till commit `9c8a0a80` (#19196)
  * IAccessible2 till commit `c9ae003` (#19196)
  * Sonic till commit `b93885d`
  * WAI-ARIA Authoring Practices Guide till commit `84b921a0` (#19196)
  * Windows Implementation Libraries (WIL) till commit `7cf4193` (#19196)

## 2025.3.4

Den här versionen åtgärdar säkerhetsproblem.

### Säkerhetsfixar

Rapportera säkerhetsproblem på ett ansvarsfullt sätt enligt NVDA:s [säkerhetspolicy](https://github.com/nvaccess/nvda/blob/master/security.md).

* Nyckeln för fjärråtkomst läcker inte längre. (#21037, [GHSA-prj7-9c78-744j](https://github.com/nvaccess/nvda/security/advisories/GHSA-prj7-9c78-744j))
* certifi har uppdaterats till 2026.10.23. ([GHSA-3j65-46c5-4grp](https://github.com/nvaccess/nvda/security/advisories/GHSA-3j65-46c5-4grp))
* För stora meddelanden kan inte längre blockera fjärråtkomst. ([GHSA-v99h-jr79-r5cr](https://github.com/nvaccess/nvda/security/advisories/GHSA-v99h-jr79-r5cr), @Cem-Kaya)
* Känslig information finns inte kvar på punktskriftsdisplayen vid avstängning eller omstart. ([GHSA-qhjv-3xf4-9c66](https://github.com/nvaccess/nvda/security/advisories/GHSA-qhjv-3xf4-9c66))
* Anslutningar till opålitliga servrar för fjärråtkomst förhindras. ([GHSA-m268-mc77-j2cr](https://github.com/nvaccess/nvda/security/advisories/GHSA-m268-mc77-j2cr))
* Om skärmridån är aktiverad i båda konfigurationerna visas skärmen inte längre tillfälligt när inställningarna återställs. (#21163)

### Ändringar

* När NVDA ESR startas på ett system som uppfyller kraven för NVDA 2026.1 frågar programmet om du vill fortsätta och erbjuder att öppna nedladdningssidan för den officiella versionen.

### Felrättningar

* NVDA ESR identifierar sig för tillägg och Tilläggsbutiken som NVDA 2025.3.3. Detta åtgärdar ett problem där Tilläggsbutiken inte kunde läsa in kompatibla tillägg.

## 2014.3

