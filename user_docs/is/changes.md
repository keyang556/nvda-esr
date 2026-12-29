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
* Battery time announcements now skip redundant "0 hours" and "0 minutes" and use proper singular/plural forms. (#9003, @tareh7z)

### Villulagfæringar

* OneCore speech resumes when an audio device becomes available after NVDA started without one, for example in a Remote Desktop session. (#21212, @helmsaccess)
* If the speech synthesizer is set to eSpeak NG and it fails to load when NVDA starts, NVDA will now attempt to fall back to OneCore before resorting to no speech. (#19603)
* Fixed a problem where some SAPI 4 voices (e.g. IBM ViaVoice) start speaking in the maximum volume instead of the current volume when speaking capital letters. (#18866, @gexgd0419)
* Capital indicators are now correctly announced when selecting single characters. (#19505, @cary-rowen)
* NVDA no longer plays a sound for spelling errors while typing if speech mode is set to on-demand or off. (#19323, @CyrilleB79)
* When a synthesizer has a fallback language for the current dialect, the language of the text being read will no longer be reported as unsupported. (#18876, @nvdaes)
* Fixed an error that could occur when NVDA checked whether a language is supported for a synthesizer with invalid languages. (#20080, @nvdaes)
* When Unicode normalization is enabled for speech, navigating by character will again correctly announce combining diacritic characters like acute ( &#x0301; ). (#18722, @LeonarddeR)
* Decorative Unicode letters such as negative squared, negative circled, and regional indicator symbol characters are now normalized to their base Latin letters when Unicode normalization is enabled. (#19608, @bramd)
* Corrected the English pronunciation of Unicode braille characters ⡸, ⢸ and ⣸, and several mathematical symbols. (#20632)
* NVDA now announces the newly focused window after switching windows with `alt+tab` or `windows+tab`, such as from Windows Terminal to Firefox, or after hiding or closing a window.
Previously, NVDA could stay silent and keep reporting the old window until focus moved again. (#20822, @nibarAhmed)
* NVDA and add-on windows now restore correctly after pressing `windows+d` followed by `alt+tab`. (#21230, @cary-rowen)
* After marking the start of text for review cursor copy with `NVDA+f9`, moving with Find or Go To no longer causes `NVDA+f10` to report that no start marker is set. (#13864, @Cary-rowen)
* The browse mode cursor highlighter now appears on content recognition results, such as when using Windows OCR. (#19168, @hwf1324)
* Fixed an issue where updates were blocked when launching the speech viewer without moving the mouse. (#21265, @hwf1324)
* The NVDA settings dialog can now be cancelled after changing the synthesizer or reverting the configuration while it is open, and the voice settings are no longer drawn on top of each other. (#6469, @akj)
* The "Start NVDA after I sign in" and "Use NVDA during sign-in" settings: (#20864, @cary-rowen)
  * Fixed an issue that could prevent automatic startup from being enabled on some systems.
  * Saving other settings no longer unexpectedly disables automatic startup.
  * If saving fails, NVDA now reports the error and continues saving other settings.
* NVDA now retries copying user settings for use during sign-in and on secure screens when a configuration file is temporarily locked. (#20118, @b-tanyileke)
* Certain settings will no longer erroneously be saved to disk when running NVDA from the launcher. (#18171)
* When upgrading NVDA, old library directories whose contents were locked are now also queued for deletion on reboot, keeping the `lib` folder clean after restart. (#19778, @kefaslungu)
* In the Input Gestures dialog, gestures including an operator while Num Lock is on will now be correctly displayed. (#19214, @CyrilleB79)
* Ensure the Input Gestures dialog is still accessible even if a new Input Gesture is not added. (#21058, @theshippeys)
* Prevent adding a duplicate gesture for the same script. (#20890, @theshippeys)
* The "Toggles on and off if the screen layout is preserved while rendering the document content" item in the "Browse mode" category of the Input Gestures dialog now behaves correctly. (#18378)
* Remote Access: NVDA now reports when connecting as the controlled computer fails, while continuing to retry the connection in the background. (#19103, @danielw97)
* NVDA will no longer open multiple disconnection confirmation dialogs if the action is triggered repeatedly. (#19442, @Cary-rowen)
* Fixed cases where NVDA was unable to retrieve information for an application, such as product name, version and architecture. (#18826, @LeonarddeR)

#### Add-on Store

* The Add-on Store no longer becomes unresponsive when navigating the list of add-ons quickly, such as by holding down an arrow key. (#17351, @christopherpross)
* The Add-on Store no longer fails to reopen after an add-on has been installed. (#19900, @CyrilleB79)
* The actions button can now be used when selecting multiple add-ons in the Add-on Store to perform batch actions, instead of just via the context menu in the add-ons list. (#19971, @amirmahdifard)
* Configuration profile triggers now activate when the Add-on Store is open. (#19583, @bramd)
* After cancelling an add-on download and reopening the Add-on Store, downloading another add-on no longer fails. (#20015, @Cary-rowen)
* NVDA no longer crashes when the Add-on Store download directory cannot be cleaned up due to file permission errors. (#19202, @christopherpross)
* Attempting to install an add-on that requires a newer version of NVDA from File Explorer no longer fails silently or shows the incompatible add-ons dialog. (#19260, #19261)
* When NVDA is configured to update add-ons automatically in the background, add-ons can be properly updated. (#18965, @nvdaes)
* NVDA now restarts reliably when requested after installing an add-on package from File Explorer. (#17925, @cary-rowen)
* Updating an add-on no longer leaves modules of the old version loaded.
This could cause errors in the updated add-on on the first start of NVDA after the update. (#18971, @LeonarddeR)

#### Applications

* In classic Microsoft Outlook and Microsoft Word with UI Automation enabled, pressing Down Arrow on the last line or pressing Control+End now reads the final line instead of an earlier line. (#21047, @chojiro)
* In Microsoft Word with UIA enabled, page changes are now correctly announced when navigating table rows that span multiple pages. (#19386, @akj)
* NVDA no longer announces "out of link" when navigating by line in some documents or edit fields, such as in Microsoft Word, Microsoft PowerPoint, and LibreOffice. (#21182, @daarshnicsanjeev)
* In Excel, when visual highlight is enabled, the focused cell is now correctly highlighted. (#19641, @CyrilleB79)
* Fixed an issue where formulas and notes were not listed in Excel's elements list when it was opened from a sheet with multiple cells selected. (#20806, @CyrilleB79)
* In PowerPoint and other Office applications, NVDA will now correctly read and navigate the edit fields in the insert hyperlink dialog. (#17390, @aryanchoudharypro)
* In Notepad++, NVDA now continues to report IME composition text in speech and braille while selecting or navigating within Chinese IME composition. (#14140, #14152, @keyang556)
* When reporting the location of the caret in classic versions of Notepad and other Win32 edit controls, text position is now more accurate. (#18767, @LeonarddeR)
* Fixed NVDA freezing when navigating in JetBrains IDEs. (#16741, @christopherpross)
* NVDA now reports the selected item when using the arrow keys in collapsed .NET Framework Windows Forms combo boxes. (#17454, @Cary-rowen)
* NVDA now reports checked ToolStrip menu items in .NET Framework Windows Forms applications using UI Automation. (#19335, @Cary-rowen)
* Object descriptions are now reported for .NET Framework Windows Forms ToolStrip menu items exposed through UI Automation. (#20486, @Cary-rowen)
* NVDA no longer fails to read the contents of wx Web View controls. (#17273, @LeonarddeR)
* Focus is no longer silent on list items in Qt-based applications (such as Telegram Desktop). (#20255, @rezabakhshilaktasaraei)
* Fixed UAC slider not being read when changing values with arrow keys. (#9356, @tareh7z)
* In Foxit PDF Editor, NVDA can once again browse PDF documents. (#20440, @cary-rowen)
* In Adobe Acrobat, NVDA now reports the correct column for every cell in tables where a header or cell in the last column spans several rows, so table navigation no longer skips that cell or reports "edge of table". (#21020, #5140, @raebened)
* Fixed `<` not being escaped in MathML in PDF documents. (#18520, @NSoiffer)
* In Windows Terminal, NVDA is less likely to report stale characters when moving the caret in delayed remote sessions such as SSH. (#19503, @sheldon-im)
* In Windows Terminal, mouse tracking now reports the line of text under the mouse pointer. (#20448, @DataTriny)

#### Braille

* HID braille displays connected via USB are now detected more reliably when they are plugged in. (#21294, @bramd)
* Braille now follows the spoken text during say all in browse mode when braille is tethered to focus. (#3287, @LeonarddeR)
* In Microsoft Word, when UIA is enabled, NVDA will no longer braille redundant table start markers at the start of table cells and at the cursor position, and leave out the cell content before the cursor. (#20938, @LeonarddeR)
* When moving Braille to the next line in LibreOffice Writer when the caret is at the start of the last line, it will now consistently move to the end of the document. (#19152, @LeonarddeR, @nvdaes)
* Incorrect information is no longer displayed in braille when navigating the list of messages in Outlook Classic. (#18993, @nvdaes)
* Braille should no longer stop following focus when moving around in the Microsoft Copilot application. (#19646, @Emil-18)
* Fixed a case where braille output would fail with an error. (#19025, @LeonarddeR)
* The HID keyboard input simulation setting for ALVA braille displays is now remembered across reconnects and restarts. (#20455, @Cary-rowen)

#### Web browsers

* In Mozilla Firefox and Chromium based browsers with native selection mode enabled, the caret no longer gets stuck when switching to focus mode, and typing in edit fields works again. (#19075, #18028, @LeonarddeR)
* In Chromium-based web browsers, opening the context menu from browse mode with the applications key or `shift+f10` no longer bounces focus back to browse mode. (#18670, @nibarAhmed)
* In web browsers such as Google Chrome and Microsoft Edge, switching between ARIA tabs with arrow keys no longer causes the newly selected tab to be announced twice. (#21166, @daarshnicsanjeev)
* NVDA now announces heading, paragraph, list, and list item children inside webpage alerts (`role="alert"`). (#14990, @mehm8128)
* In web browsers, NVDA now announces the labels of enclosing regions and groupings when tabbing to an element with the application role. (#20753)
* When moving to an ARIA grid cell in focus mode in web browsers, NVDA no longer reports both the row and column headers even if only the row or only the column changed. (#17750, @jcsteh)
* In browse mode in web browsers, NVDA no longer sometimes treats controls with 0 visual width or height as invisible.
This technique is sometimes used to make content accessible to screen readers without it being visible visually.
Such controls will now be accessible in browse mode where they weren't before. (#13897, @jcsteh)
* In Firefox browse mode, the accessible name of form controls (such as checkboxes and radio buttons) is now correctly announced when the control has an `aria-label` and an associated `<label>` element that contains only `aria-hidden` content. (#19409, @bramd)
* In Mozilla Firefox, reporting annotation details now works correctly in focus mode on controls which are not editable text. (#20208, @jcsteh)
* In browse mode in Mozilla Firefox, NVDA no longer fails to read content containing markup with invalid XML attribute names. (#7173, @akj)
* In Chromium browsers, if a document contains links with a malformed URL, reading the document will be possible again. (#19125, @nvdaes)
* In Chromium based browsers, NVDA no longer reports invalid math formatting for ARIA `role="math"` elements with an author-provided accessible name and no MathML. (#20727, @cary-rowen)
* MathML in Chromium is more reliably read after NVDA starts or restarts. (#20049, @RyanMcCleary)
* The `NVDA+k` command now correctly reports the destination of links containing formatted text, such as bold or italics. (#19428, @Cary-rowen)
* NVDA should no longer fail to navigate tables, read editable text fields or enable native app selection mode in Web browsers after a random period of time. (#16020)

#### Performance

* When an application stops responding, NVDA no longer freezes or floods its log with errors; it stays responsive and drops UIA and MSAA events from the unresponsive application until it recovers. (#16749, @heath-toby)
* NVDA recovers more quickly when an application stops responding; in particular, switching away from a hung application returns NVDA to responsiveness immediately. (#20169, @heath-toby)
* NVDA will attempt to recover more quickly from freezes in some applications, especially those written in Java. (#14396, @thgcode)
* Reduced lag on UI Automation text change events, improving the responsiveness of controls such as combo boxes and of File Explorer, by using the cached element class name instead of a live cross-process fetch. (#16749, @heath-toby)
* Fixed an issue that could make NVDA progressively less responsive each time Windows Terminal, Windows Console, or a Microsoft Word document accessed via UI Automation regained focus. (#21326, @codeofdusk)
* Fixed excessive resource usage and highlight flickering when using Visual Highlight. (#17434, @hwf1324)
* NVDA now detects and stops repeated crash loops to prevent system lockups when startup failures occur. (#19133, @derekriemer)
* NVDA should no longer cause File Explorer or other applications to crash when NVDA is exited or restarted. (#16207)
* NVDA no longer floods its log with errors while Windows is locked and a browse mode document keeps updating in the background, such as a playing video in Mozilla Firefox. (#18861, @bramd)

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
* The remote Python console, available when running NVDA from source, works again. (#20626, @LeonarddeR)
* Fixed behavior of `TextInfo.collapse()` - previously it was moving TextInfo to the next paragraph in some cases. (#18320, @mltony)
* Fixed behavior of `OffsetTextInfo.move()` - previously it wouldn't move to the very end of the document unless moving by character. (#18348, @mltony)
* Fixed a race condition in `nvdaController_speakSsml` with `asynchronous=False` where a `speechCanceled` signal fired between `queueFunction` returning and the synth thread executing the `CallbackCommand` would not be caught, causing the call to block indefinitely. (#20220, @LeonarddeR)
* Handlers registered on an `extensionPoints` registrar (`Action`, `Filter`, `Decider`, `AccumulatingDecider`, `Chain`) may now register or unregister handlers while being called, without raising `RuntimeError: OrderedDict mutated during iteration`. (#20545, @LeonarddeR)
  * `HandlerRegistrar.handlers` now iterates over a snapshot of the registered handlers taken before the first handler is yielded.
* `keyboardHandler.KeyboardInputGesture.fromName` now treats the non modifier key as the main key, regardless of its position in the name. (#8201, @LeonarddeR)
  * For example, `alt+b+control` now creates the same gesture as `alt+control+b`.
  * When the name contains only modifiers, the last key remains the main key.
  * A `ValueError` is now raised for names with multiple non modifier keys, unknown key names, or an empty name.
* Subclasses of `browseMode.BrowseModeDocumentTreeInterceptor` that support screen layout being on and off should override the `_toggleScreenLayout` method, rather than implementing `script_toggleScreenLayout` directly. (#19487)
* Added `api.fakeNVDAObjectClasses` set and `api.isFakeNVDAObject` function to identify fake NVDAObject instances. (#19168, @hwf1324)
* `synthDriverHandler.setSynth` and `synthDriverHandler.findAndSetNextSynth` now attempt to find fallback synthesizers starting from the start of `defaultSynthPriorityList`, rather than starting immediately after `name` or `currentSynthName`, respectively. (#19603)
* Overlapped writes in `hwIo.base.IoBase` now wait for completion on a dedicated event rather than on the device handle.
A read completing on the same handle no longer ends the wait while the write is still pending. (#20569, @LeonarddeR)
  * `IoBase.write` now raises `OSError` when a write fails, instead of returning silently.
  * Closing a device now cancels a pending write, and repeated `close()` calls are safe.
  * A failure to start a background read is now reported through the driver's read error callback, instead of silently ending the read loop.
* The type of the `installDate` property of `addonStore.models.addon.AddonManifestModel` and `addonStore.models.addon.InstalledAddonStoreModel` is now `datetime | None`. (#19901, @CyrilleB79)
* A new method has been added to the UIA.UIA class, called `_getUIACacheablePropertyValue_handlesCOMErrors`. (#19713, @Emil-18)
  * This method calls `_getUIACacheablePropertyValue`, and takes an extra argument (`onError`) that specifies the value that should be returned if a `COMError` is raised.
* `textInfos.OffsetsTextInfo.allowMoveToOffsetPastEnd` is deprecated.
Use the `OffsetsTextInfo.allowMoveToUnitOffsetPastEnd` method instead. (#19152, @LeonarddeR)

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

