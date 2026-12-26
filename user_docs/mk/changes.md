# Што е ново во НВДА


## 2025.4

Liblouis, Unicode CLDR и eSpeak NG се ажурирани.

### Безбедносни поправки

Ве молиме одговорно пријавувајте безбедносни проблеми, следејќи ја [безбедносната политика](https://github.com/nvaccess/nvda/blob/master/security.md) на NVDA.

* Python е ажуриран на 3.11.18. ([python-build-standalone](https://github.com/astral-sh/python-build-standalone))
* cryptography е ажуриран на 48.0.1. ([GHSA-537c-gmf6-5ccf](https://github.com/advisories/GHSA-537c-gmf6-5ccf), [GHSA-m959-cc7f-wv43](https://github.com/advisories/GHSA-m959-cc7f-wv43), [GHSA-r6ph-v2qm-q3c2](https://github.com/advisories/GHSA-r6ph-v2qm-q3c2))
* Requests е ажуриран на 2.34.2. ([GHSA-9hjg-9r4m-mvj7](https://github.com/advisories/GHSA-9hjg-9r4m-mvj7), [GHSA-gc5v-m9x4-r6x2](https://github.com/advisories/GHSA-gc5v-m9x4-r6x2))
* urllib3 е ажуриран на 2.8.1. ([GHSA-2xpw-w6gg-jr37](https://github.com/advisories/GHSA-2xpw-w6gg-jr37), [GHSA-38jv-5279-wg99](https://github.com/advisories/GHSA-38jv-5279-wg99), [GHSA-8988-9cw3-xx77](https://github.com/advisories/GHSA-8988-9cw3-xx77), [GHSA-gm62-xv2j-4w53](https://github.com/advisories/GHSA-gm62-xv2j-4w53), [GHSA-qccp-gfcp-xxvc](https://github.com/advisories/GHSA-qccp-gfcp-xxvc), [GHSA-vxq7-64xx-v4gw](https://github.com/advisories/GHSA-vxq7-64xx-v4gw))
* idna е ажуриран на 3.22. ([GHSA-65pc-fj4g-8rjx](https://github.com/advisories/GHSA-65pc-fj4g-8rjx))
* lxml е ажуриран на 6.1.3. ([GHSA-vfmq-68hx-4jfw](https://github.com/advisories/GHSA-vfmq-68hx-4jfw))
* PyMdown Extensions е ажуриран на 11.0.1. ([GHSA-62q4-447f-wv8h](https://github.com/advisories/GHSA-62q4-447f-wv8h), [GHSA-9xwg-3r6f-jcx2](https://github.com/advisories/GHSA-9xwg-3r6f-jcx2), [GHSA-gm37-52c6-37mw](https://github.com/advisories/GHSA-gm37-52c6-37mw))

### Промени

* Ажурирања на компоненти:
  * Liblouis е ажуриран на [3.40.0](https://github.com/liblouis/liblouis/releases/tag/v3.40.0). (#21243, @LeonarddeR)
    * Додадени се нови табели за киргиски и за украински со европски букви.
    * Додадени се нови табели за елфдалски, сами, маорски, новозеландско унифицирано англиско брајово писмо и хаитски креолски, норвешка табела за шпански текст и дополнителни шведски варијанти со 6 и 8 точки.
    * Додадени се нови италијански и естонски табели со 6 точки.
    * Додадени се јапонско брајово писмо (Rokuten Kanji), македонско некратено брајово писмо и англиски степен 3.
  * eSpeak NG е ажуриран на [commit `c6c19ba85`](https://github.com/nvaccess/espeak-ng/commit/c6c19ba855410c788a0afbd9b517b9ae66f19986).
    * Додадена е поддршка за лигурски и абхаски.
  * CLDR е ажуриран на 48.2. (#20234, @OzancanKaratas)

### Измени за програмерите

Погледнете го [водичот за програмери](https://download.nvaccess.org/documentation/developerGuide.html#API) за информации за процесот на застарување и отстранување на API на NVDA.

* Ажурирања на компоненти:
  * wxPython на 4.2.5.
  * comtypes на 1.4.16. (#20707)
  * py2exe на 0.14.2.0. (#20707, #20260, @LeonarddeR)
  * certifi на 2026.11.20.
  * url-normalize на 3.0.1.
  * pycaw на 20260927.
  * nh3 на 0.3.7.
  * typing-extensions на 4.16.0.
  * markdown на 3.11.2.
  * crowdin-api-client на 1.30.0.
  * scons на 4.11.1.
  * setuptools на 84.2.1.
  * robotframework на 7.5.
  * unittest-xml-reporting на 4.0.0. (#20707)
  * uv на 0.13.9.
  * pre-commit на 4.7.0.
  * LicenseCheck на 2025.1 (#18728, @bramd)
  * Configobj на commit `9c8a0a80` (#19196)
  * IAccessible2 на commit `c9ae003` (#19196)
  * Sonic на commit `b93885d`
  * WAI-ARIA Authoring Practices Guide на commit `84b921a0` (#19196)
  * Windows Implementation Libraries (WIL) на commit `7cf4193` (#19196)

## 2025.3.4

Оваа верзија поправа безбедносни проблеми.

### Безбедносни поправки

Ве молиме одговорно пријавувајте безбедносни проблеми, следејќи ја [безбедносната политика](https://github.com/nvaccess/nvda/blob/master/security.md) на NVDA.

* Спречено е откривањето на клучот за далечински пристап. (#21037, [GHSA-prj7-9c78-744j](https://github.com/nvaccess/nvda/security/advisories/GHSA-prj7-9c78-744j))
* certifi е ажуриран на 2026.10.23. ([GHSA-3j65-46c5-4grp](https://github.com/nvaccess/nvda/security/advisories/GHSA-3j65-46c5-4grp))
* Преголемите пораки веќе не ја блокираат услугата за далечински пристап. ([GHSA-v99h-jr79-r5cr](https://github.com/nvaccess/nvda/security/advisories/GHSA-v99h-jr79-r5cr), @Cem-Kaya)
* При исклучување или рестартирање не остануваат чувствителни податоци на брајовиот екран. ([GHSA-qhjv-3xf4-9c66](https://github.com/nvaccess/nvda/security/advisories/GHSA-qhjv-3xf4-9c66))
* Спречено е поврзувањето со недоверливи сервери за далечински пристап. ([GHSA-m268-mc77-j2cr](https://github.com/nvaccess/nvda/security/advisories/GHSA-m268-mc77-j2cr))
* Ако завесата на екранот е вклучена во двете конфигурации, екранот повеќе не се појавува накратко при враќање или ресетирање на поставките. (#21163)

### Промени

* Кога NVDA ESR се стартува на систем што ги исполнува барањата на NVDA 2026.1, прашува дали да продолжи и нуди отворање на страницата за преземање на официјалната верзија.

### Исправки на грешките

* NVDA ESR им се претставува на додатоците и на продавницата за додатоци (Add-on Store) како NVDA 2025.3.3. Со ова е поправен проблемот поради кој продавницата за додатоци не можеше да ги вчита компатибилните додатоци.

## 2017.4

### Новите функции

* In browse mode, it is now possible to skip past/to the start of landmarks using the skip to end/beginning of container commands (comma/shift+comma). (#5482)
* In Firefox, Chrome and Internet Explorer, quick navigation to edit fields and form fields now includes editable rich text content (I.e. contentEditable). (#5534)
* In web browsers, the Elements List can now list form fields and buttons. (#588)
* Initial support for Windows 10 on ARM64. (#7508)
* Early support for reading and interactive navigation of mathematical content for Kindle books with accessible math. (#7536)
* Added support for Azardi e-book reader. (#5848)
* Version information for addons is now reported when being updated. (#5324)
* Added support for new command line parameters to create a portable copy of NVDA. (#6329)
* Support for Microsoft Edge running within Windows Defender Application Guard (#7600)
* If running on a laptop or tablet, NVDA will now report when a charger is connected/disconnected, and when the screen orientation changes. (#4574, #4612)

### Промени

* The minimum supported Operating System for NVDA is now Windows 7 with Service Pack 1, or Windows Server 2008 R2 with Service Pack 1. (#7546)
* Web dialogs in Firefox and Chrome web browsers now automatically use browse Mode, unless inside of a web application. (#4493)
* In browse mode, tabbing and moving with quick navigation commands no longer announces jumping out of containers such as lists and tables, which makes navigating more efficient. (#2591)
* In Browse mode for Firefox and Chrome, the name of form field groups are now announced when moving into them with quick navigation or when tabbing. (#3321)
* In browse mode, the quick navigation command for embedded objects (o and shift+o) now includes audio and video elements as well as elements with the aria roles application and dialog. (#7239)
* Espeak-ng has been updated (to commit 01919cd48a566cdf34347784b2e74554b376e900), this resolves some issues with producing release builds. (#7385)
* On the third activation of the 'read status bar' command, it's contents is copied to the clipboard. (#1785)
* When assigning gestures to keys on a Baum display, you can limit them to the model of the braille display in use (e.g. VarioUltra or Pronto). (#7517)
* The hotkey for the filter field in the elements list in browse mode is changed from alt+f to alt+e. (#7569)

### Исправки на грешките

* Links are now indicated in braille in applications such as Microsoft Word. (#6780)
* NVDA no longer becomes noticeably slower when many tabs are open in either Firefox or Chrome web browsers. (#3138)
* Cursor routing for the MDV Lilli Braille display no longer incorrectly moves one braille cell ahead of where it should be. (#7469)
* In Internet Explorer and other MSHTML documents, the HTML5 required attribute is now supported to indicate the required state of a form field. (#7321)
* Braille displays are now updated when typing Arabic characters in a left-aligned WordPad document (#511).
* Accessible labels for controls in Mozilla Firefox are now more readily reported in browse mode when the label does not appear as content itself. (#4773)
* On windows 10 Creaters Update, NVDA can again access Firefox after a restart of NVDA. (#7269)
* When restarting NVDA with Mozilla Firefox in focus, browse mode will again be available, though you may need to alt+tab away and back again. (#5758)
* It is now possible to access math content in Google Chrome on a system with out Mozilla Firefox installed. (#7308)
* The Operating System and other applications should be more stable directly after installing NVDA before rebooting, as compaired with installs of previous NVDA versions. (#7563)
* When using a content recognition command (e.g. NVDA+r), NVDA now reports an error message instead of nothing if the navigator object has disappeared. (#7567)

### Измени за програмерите

Информациите за програмери не се преведени, ве молиме, погледнете [англијска верзија на овој документ](../en/changes.html).

## Постари верзии

Информациите за постарите верзии не се преведени, ве молиме, ’погледнете [англијска верзија на овој документ](../en/changes.html).

