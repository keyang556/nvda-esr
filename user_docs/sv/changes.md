# Vad är nytt i NVDA


## 2025.3.4

Den här versionen åtgärdar säkerhetsproblem.

### Säkerhetsfixar

[Säkerhetspolicy](https://github.com/nvaccess/nvda/blob/master/security.md)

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

