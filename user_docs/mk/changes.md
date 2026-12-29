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
* Battery time announcements now skip redundant "0 hours" and "0 minutes" and use proper singular/plural forms. (#9003, @tareh7z)

### Исправки на грешките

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

