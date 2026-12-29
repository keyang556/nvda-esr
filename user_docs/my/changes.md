# NVDA ၏လုပ်ဆောင်ချက်အသစ်များ


## 2025.4

Liblouis၊ Unicode CLDR နှင့် eSpeak NG တို့ကို အဆင့်မြှင့်ထားသည်။

### လုံခြုံရေးဆိုင်ရာ ပြင်ဆင်ချက်များ

လုံခြုံရေးပြဿနာများကို NVDA ၏ [လုံခြုံရေးမူဝါဒ](https://github.com/nvaccess/nvda/blob/master/security.md) နှင့်အညီ တာဝန်သိစွာ သတင်းပို့ပါ။

* Python ကို 3.11.18 သို့ အဆင့်မြှင့်ထားသည်။ ([python-build-standalone](https://github.com/astral-sh/python-build-standalone))
* cryptography ကို 48.0.1 သို့ အဆင့်မြှင့်ထားသည်။ ([GHSA-537c-gmf6-5ccf](https://github.com/advisories/GHSA-537c-gmf6-5ccf), [GHSA-m959-cc7f-wv43](https://github.com/advisories/GHSA-m959-cc7f-wv43), [GHSA-r6ph-v2qm-q3c2](https://github.com/advisories/GHSA-r6ph-v2qm-q3c2))
* Requests ကို 2.34.2 သို့ အဆင့်မြှင့်ထားသည်။ ([GHSA-9hjg-9r4m-mvj7](https://github.com/advisories/GHSA-9hjg-9r4m-mvj7), [GHSA-gc5v-m9x4-r6x2](https://github.com/advisories/GHSA-gc5v-m9x4-r6x2))
* urllib3 ကို 2.8.1 သို့ အဆင့်မြှင့်ထားသည်။ ([GHSA-2xpw-w6gg-jr37](https://github.com/advisories/GHSA-2xpw-w6gg-jr37), [GHSA-38jv-5279-wg99](https://github.com/advisories/GHSA-38jv-5279-wg99), [GHSA-8988-9cw3-xx77](https://github.com/advisories/GHSA-8988-9cw3-xx77), [GHSA-gm62-xv2j-4w53](https://github.com/advisories/GHSA-gm62-xv2j-4w53), [GHSA-qccp-gfcp-xxvc](https://github.com/advisories/GHSA-qccp-gfcp-xxvc), [GHSA-vxq7-64xx-v4gw](https://github.com/advisories/GHSA-vxq7-64xx-v4gw))
* idna ကို 3.22 သို့ အဆင့်မြှင့်ထားသည်။ ([GHSA-65pc-fj4g-8rjx](https://github.com/advisories/GHSA-65pc-fj4g-8rjx))
* lxml ကို 6.1.3 သို့ အဆင့်မြှင့်ထားသည်။ ([GHSA-vfmq-68hx-4jfw](https://github.com/advisories/GHSA-vfmq-68hx-4jfw))
* PyMdown Extensions ကို 11.0.1 သို့ အဆင့်မြှင့်ထားသည်။ ([GHSA-62q4-447f-wv8h](https://github.com/advisories/GHSA-62q4-447f-wv8h), [GHSA-9xwg-3r6f-jcx2](https://github.com/advisories/GHSA-9xwg-3r6f-jcx2), [GHSA-gm37-52c6-37mw](https://github.com/advisories/GHSA-gm37-52c6-37mw))

### ပြောင်းလဲမှုများ

* အစိတ်အပိုင်း အဆင့်မြှင့်မှုများ -
  * Liblouis ကို [3.40.0](https://github.com/liblouis/liblouis/releases/tag/v3.40.0) သို့ အဆင့်မြှင့်ထားသည်။ (#21243, @LeonarddeR)
    * ကာဂျစ်ဘာသာနှင့် ဥရောပအက္ခရာများပါသော ယူကရိန်းဘာသာအတွက် ဇယားအသစ်များ ထည့်သွင်းထားသည်။
    * Elfdalian၊ Sami၊ Maori၊ နယူးဇီလန် Unified English Braille နှင့် Haitian Creole ဇယားအသစ်များ၊ စပိန်စာသားအတွက် နော်ဝေဇယားတစ်ခုနှင့် ဆွီဒင် ၆ စက်နှင့် ၈ စက် ပုံစံအပိုများ ထည့်သွင်းထားသည်။
    * အီတလီနှင့် အက်စ်တိုးနီးယား ၆ စက် ဇယားအသစ်များ ထည့်သွင်းထားသည်။
    * ဂျပန် (Rokuten Kanji) ဘရေးလ်၊ မက်ဆီဒိုးနီးယား အကျဉ်းမချုံးသော ဘရေးလ်နှင့် အင်္ဂလိပ် အဆင့် ၃ ထည့်သွင်းထားသည်။
  * eSpeak NG ကို [commit `c6c19ba85`](https://github.com/nvaccess/espeak-ng/commit/c6c19ba855410c788a0afbd9b517b9ae66f19986) သို့ အဆင့်မြှင့်ထားသည်။
    * Ligurian နှင့် Abkhaz ဘာသာအတွက် ပံ့ပိုးမှု ထည့်သွင်းထားသည်။
  * CLDR ကို 48.2 သို့ အဆင့်မြှင့်ထားသည်။ (#20234, @OzancanKaratas)
* Battery time announcements now skip redundant "0 hours" and "0 minutes" and use proper singular/plural forms. (#9003, @tareh7z)

### အမှားပြင်ဆင်ချက်များ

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

### ဆော့ဖ်ဝဲရေးသားသူများအတွက် ပြောင်းလဲမှုများ

NVDA ၏ API ကို အသုံးပြုရန် မသင့်တော့ကြောင်း သတ်မှတ်ခြင်းနှင့် ဖယ်ရှားခြင်း လုပ်ငန်းစဉ်အကြောင်း သိရှိရန် [developer guide](https://download.nvaccess.org/documentation/developerGuide.html#API) ကို ကြည့်ပါ။

* အစိတ်အပိုင်း အဆင့်မြှင့်မှုများ -
  * wxPython ကို 4.2.5 သို့။
  * comtypes ကို 1.4.16 သို့။ (#20707)
  * py2exe ကို 0.14.2.0 သို့။ (#20707, #20260, @LeonarddeR)
  * certifi ကို 2026.11.20 သို့။
  * url-normalize ကို 3.0.1 သို့။
  * pycaw ကို 20260927 သို့။
  * nh3 ကို 0.3.7 သို့။
  * typing-extensions ကို 4.16.0 သို့။
  * markdown ကို 3.11.2 သို့။
  * crowdin-api-client ကို 1.30.0 သို့။
  * scons ကို 4.11.1 သို့။
  * setuptools ကို 84.2.1 သို့။
  * robotframework ကို 7.5 သို့။
  * unittest-xml-reporting ကို 4.0.0 သို့။ (#20707)
  * uv ကို 0.13.9 သို့။
  * pre-commit ကို 4.7.0 သို့။
  * LicenseCheck ကို 2025.1 သို့ (#18728, @bramd)
  * Configobj ကို commit `9c8a0a80` သို့ (#19196)
  * IAccessible2 ကို commit `c9ae003` သို့ (#19196)
  * Sonic ကို commit `b93885d` သို့
  * WAI-ARIA Authoring Practices Guide ကို commit `84b921a0` သို့ (#19196)
  * Windows Implementation Libraries (WIL) ကို commit `7cf4193` သို့ (#19196)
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

ဤဗားရှင်းတွင် လုံခြုံရေးပြဿနာများကို ပြင်ဆင်ထားသည်။

### လုံခြုံရေးဆိုင်ရာ ပြင်ဆင်ချက်များ

လုံခြုံရေးပြဿနာများကို NVDA ၏ [လုံခြုံရေးမူဝါဒ](https://github.com/nvaccess/nvda/blob/master/security.md) နှင့်အညီ တာဝန်သိစွာ သတင်းပို့ပါ။

* အဝေးမှ ဝင်ရောက်အသုံးပြုရန် သော့ ပေါက်ကြားမှုကို ပြင်ဆင်ထားသည်။ (#21037, [GHSA-prj7-9c78-744j](https://github.com/nvaccess/nvda/security/advisories/GHSA-prj7-9c78-744j))
* certifi ကို 2026.10.23 သို့ အဆင့်မြှင့်ထားသည်။ ([GHSA-3j65-46c5-4grp](https://github.com/nvaccess/nvda/security/advisories/GHSA-3j65-46c5-4grp))
* ကြီးမားလွန်းသော မက်ဆေ့ချ်များကြောင့် အဝေးမှ ဝင်ရောက်သည့် ဝန်ဆောင်မှု ရပ်တန့်ခြင်းကို တားဆီးထားသည်။ ([GHSA-v99h-jr79-r5cr](https://github.com/nvaccess/nvda/security/advisories/GHSA-v99h-jr79-r5cr), @Cem-Kaya)
* ကွန်ပျူတာကို ပိတ်ချိန် သို့မဟုတ် ပြန်ဖွင့်ချိန်တွင် ဘရေးလ်မျက်နှာပြင်ပေါ်၌ လျှို့ဝှက်အချက်အလက်များ မကျန်တော့ပါ။ ([GHSA-qhjv-3xf4-9c66](https://github.com/nvaccess/nvda/security/advisories/GHSA-qhjv-3xf4-9c66))
* ယုံကြည်စိတ်ချရမှုမရှိသော အဝေးထိန်းဆာဗာသို့ ချိတ်ဆက်ခြင်းကို ပြင်ဆင်ထားသည်။ ([GHSA-m268-mc77-j2cr](https://github.com/nvaccess/nvda/security/advisories/GHSA-m268-mc77-j2cr))
* ယခင်နှင့် လက်ရှိ ဆက်တင်နှစ်ခုစလုံးတွင် မျက်နှာပြင်ကာကို ဖွင့်ထားပါက ဆက်တင်များကို ပြန်ယူချိန် သို့မဟုတ် ပြန်လည်သတ်မှတ်ချိန်၌ မျက်နှာပြင်ကို ခဏတာ မြင်ရခြင်း မရှိတော့ပါ။ (#21163)

### ပြောင်းလဲမှုများ

* NVDA 2026.1 ၏ လိုအပ်ချက်များနှင့် ကိုက်ညီသော စနစ်တွင် NVDA ESR ကို စတင်သောအခါ ဆက်လုပ်လိုခြင်း ရှိမရှိ မေးပြီး တရားဝင်ဗားရှင်း ဒေါင်းလုဒ်စာမျက်နှာကို ဖွင့်ရန် ရွေးချယ်ခွင့်ပေးပါသည်။

### အမှားပြင်ဆင်ချက်များ

* NVDA ESR သည် add-on များနှင့် Add-on Store တို့အား မိမိကိုယ်ကို NVDA 2025.3.3 အဖြစ် ဖော်ပြပါသည်။ ၎င်းသည် Add-on Store က ကိုက်ညီသော add-on များကို မဖွင့်နိုင်သည့် ပြဿနာကို ပြင်ဆင်ပေးပါသည်။

## 2017.2

### လုပ်ဆောင်ချက်အသစ်များ

* Microsoft Excel ရဲ့ Cell border များ၏အချက်အလက်များကို ယခုအခါ `NVDA+f`နိပ်ခြင်းဖြင့် သိရှိနိုင်သည်။ (#3044)
* aria-current attributes များအတွက် ထောက်ပံ့မှု့စနစ်များ ဖြည့်စွက်ထည့်သွင်းထားသည်။ (#6358)
* Microsoft Edge အတွက် ဘာသာစကားအလိုအလျောက်ပြောင်းသည့်စနစ်အား ဖြည့်စွက်ထားသည်။ (#6852)

== အမှားပြင်ဆင်ချက်များ ==
* အင်တာနက်စာမျက်နှာမှ Menu ပါအချက်အလက် (checkboxes နှင့် radio buttons) များအား ယခုအခါ browse mode အနေထားဖြင့် အတည်ပြု (activate) ပြုလုပ်နိုင်ပါသည်။ (#6735)
* Excel sheet တွေရဲ့အမည်ကို ယခုအခါ ကောင်းစွာဖတ်ပြနိုင်ပါသည်။ (#6848)
* Configuration profile မှ ESC ဖြင့်ထွတ်သည့်အခါ ပေါ်လာသော "Confirm Deletion" dialog အားပယ်ဖြတ်ပြီးဖြစ်သည်။ (#6851)
* Mozilla Firefox နှင့်ဆက်စပ် Gecko applications တွေရဲ့လုပ်ဆောင်ချက်တွေအား အသုံးပြုတဲ့အခါ ဖြစ်ပေါ်တတ်တဲ့ ပြသနာများအားဖြေရှင်းထားသည်။ (#6885)
* Screen Review နှင့်နောက်ခံအရောင်ကိုဖော်ပြသည့် လုပ်ဆောင်ချက်သည် စာသားများအား ရောင်ပြန်နောက်ခံနှင့် အသုံးပြုသောအခါတွင်လည်း ဖော်ပြချက်က ပိုမိုတိကျလာသည်။ (#6467)  
* Internet Explorer 11 မှာပါဝင်တဲ့ aria-describedby အပါဝင် ID အများအပြား နဲ့ iframes တို့ကို ထောက်ပံ့ပေးနိုင်မှု့ဟာ ပိုမိုတိုးတက်လာပါတယ်။(#5784) 
* (Windows Creaters Update) မှာ NVDA ရဲ့  audio ducking စနစ် (ဉပမာ- Duck with speech and sounds, always duck နဲ့ no ducking) တို့ကိုယခင်ထွတ်ရှိခဲ့တဲ့ Windows တွေမှာ အသုံးပြုနိုင်သလို ယခုလည်းဆက်လက်အသုံးပြုနိုင်ပါသည်။ (#6933)
* ယခင်က တိကျတဲ့ UIA ထိန်းချုပ်မှု့တွေမှာပါဝင်တဲ့ အလွတ် ၂ နေရာကို ကီးဘုတ် shortcut တွေထဲကနေ ထုတ်ပယ်လိုက်ပါသည်။ (#6790)
* ကီးဘုတ် Shortcut ဖော်ပြရာတွင် Space ၂ ခုကို  UIA Control များတွင့်ထည့်သွင်းထားခြင်းမရှိတော့ပါ။

== Developers များအတွက်ပြောင်းလဲမှုများ ==
* Commandline arguments တွေအားယခုအခါ optparser ဖြင့်မဟုတ်ဘဲ Python’s argparser module ဖြင့်အသုံးပြုရနိုင်ပါသည်။ ဤနည်းအားဖြင့် အချို့  options (ဉပမာ- -r and -q) စသည်တို့အား အထူးသဖြင့် စနစ်တကျကိုင်တွယ်နိုင်မည်ဖြစ်ပါသည်။ (#6865)
* core.callLater သည် ယခုအခါတွင် ပုံမှန်အခြေနေမဖြစ်ပါက NVDA ၏ main queue အဖြစ်ပြောင်းလဲသွားသည်။(#6797) 
* InputGesture.identifiers property ကိုပြောင်းလဲလိုက်ပါသည်။ ထို့ကြောင့် ပုံမှန်အနေထားသို့မရရှိနိုင်တော့ပါ။(#6945)
* ကလပ်ခွဲများကို ပုံမှန်အခြေတိုင်း ပြန်လည်စစ်ဆေးစရာမလိုတော့ပါ။
* normalizes the identifiers ကိုသုံးလိုလျှင် InputGesture.normalizes identifiers property ကိုသုံးပါ။
* ယခုအခါ InputGesture.identifiers property ကို ပယ်ဖျတ်ပြီးသားဖြစ်သည်။ အကယ်၍သုံးလိုလျှင် ၀ ကိုအစားထိုး၍သုံးပါ။(#6945)

= 2017.1 =
NVDA_2017 မှာအထူးပါဝင်တာတွေကတော့ Microsoft Word တွင်section နှင့် text columns များကို လွယ်ကူစွာသိနိုင်အောင်ဆောင်ရွက်ထားသည်။ ထို့ပြင် Kindle for PC တွင်လဲ စာဖတ်ခြင်း၊ note စာအုပ်ပြုလုပ်ခြင်းနှင့်ကာစာရွေ့လျှားမှုများကိုလဲပြုလုပ်နိုင်ပြီဖြစ်ပြီး Microsoft Edge ကိုလဲပိုမိုအသုံးပြုနိုင်ပြီဖြစ်သည်။

== လုပ်ဆောင်ချက်အသစ်များ ==
* Microsoft Word တွင် section brake နှင့် section number အမျိုးအစားများကို ပိုမိုသိရှိနိုင်ပြီဖြစ်သည်။ ထိုလုပ်ဆောင်ချက်များကိုDocument formatting မှ Report page number ကိုအမှန်ခြစ်ပြုလုပ်၍ အသုံးပြုနိုင်ပါသည်။Microsoft word တွင် text columns တို့ကိုလည်း သိရှိနိုင်ပြီဖြစ်သည်။ ထိုလုပ်ဆောင်ချက်များကို page number ကိုအမှန်ခြစ်၍ အသုံးပြုနိုင်ပါသည်။ (#5946)
* ထိုလုပ်ဆောင်ချက်များကိုDocument formatting မှ Report page number ကိုအမှန်ခြစ်ပြုလုပ်၍ အသုံးပြုနိုင်ပါသည်။Microsoft word တွင် text columns တို့ကိုလည်း သိရှိနိုင်ပြီဖြစ်သည်။ ထိုလုပ်ဆောင်ချက်များကို page number ကိုအမှန်ခြစ်၍ အသုံးပြုနိုင်ပါသည်။ (#5946) 
* အလိုအလျှောက်ဘာသာစကားပြောင်းခြင်း (Automatic switching) ကို Wordpad တွင် အသုံးပြုနိုင်ပြီဖြစ်သည်။ (#6555) 
* NVDA find command (NVDA+control+f) ကိုလည်း Microsoft Edge ၏ browse mode တွင်အသုံးပြုနိုင်ပါပြီ။ (#6580)
* Browse mode တွင် button အတွက် အသုံးပြုသော (B shift+B) ကို Microsoft Edge တွင်လုပ်ဆောင်နိုင်ပြီဖြစ်သည်။ (#6577)
* Microsoft Excel တွင် sheet တစ်ခုကို copy ပြုလုပ်နေချိန်တွင် column နှင့် row headers တို့ကိုမှတ်သားထားပြီး ပြန်လည်အသုံးပြုနိုင်ပါသည်။ (#6628)
* စာဖတ်ရှုခြင်းနှင့် စာအုပ်များကိုလေ့လာခြင်းစသည့်လုပ်ဆောင်ချက်များကို Kindle for PC တွင် စတင်လုပ်ဆောင်နိုင်ပါသည်။ ထို့ပြင် Links များဖြင့်လုပ်ဆောင်ခြင်းအပါအဝင် footnotes, graphics, အထူးပြုစာသားများနှင့် အသုံးပြုသူများ၏ မှတ်စုများရေးသားခြင်းများပါဝင်ပါသည်။ အသေးစိပ်ကို NVDA User guide မှ Kindle for PC အခန်းတွင်လေ့လာနိုင်ပါသည်။ (#6247, #6638)
* Browse mode ၏ Table navigation ကိုလည်း Microsoft Edge တွင်ဆောင်ရွက်နိုင်ပါပြီ။ (#6594)
* Microsoft Excel တွင် review cursor ၏ တည်ရှိမှုကိုသိနိုင်သည့် Command Key- [NVDA+numpad](delete) (desktop keyboard) [NVDA+delete] (laptop keyboard) သည် worksheet နာမည်နှင့် ဆဲလ်ကွက်၏ တည်နေရာများကိုသိရှိနိုင်ပြီဖြစ်သည်။ (#6613)
* NVDA ၏ exit option တွင်လည်း restart with debug level logging option ကိုထပ်ပေါင်းထည့်ထားပါသည်။ (#6689)

### ပြောင်းလဲမှုများ

* Braillecursor blink ကြိမ်နူန်းသည် ယခုအခါ အနည်းဆုံး 200 ms ရှိပါသည်။ ယခင်က ဤကြိမ်နူန်းအား လျော့ထားခဲ့ပါက ယခုအခါ 200 ms တို့တိုးမြင့်သွားမည်ဖြစ်ပါသည်။ (#6470)
* Braille setting တွင် Braille cursor blinking စနစ် ထည့်နိုင် ဖြုတ်နိုင်သော check box တစ်ခုဖန်တီးပြီးအသုံးပြုရာတွင်ပိုမိုလွယ်ကူစေပါသည်။ (#6470)
* E-speak NG ကိုလည်း ဇန်နဝါရီလ ၁၀ ရက်နေ့တွင်ထပ်မှန်အဆင့်မြှင့်တင်ခဲ့ပါသည်။ (#6717)
* Windows 10 ၏ အဆင့်မြှင့်တင်ချက်အရ Always duck mode ကိုUpdate ပြုလုပ်ထားသော windows10 တွင်အသုံးမပြုနိုင်ပါ။ ယခင် windows 10 တွင်သာအသုံးပြုနိုင်ပါသည်။ (#6684)
* Windows 10 ၏ ပြောင်းလဲမှုအရ duck when outputting speech and sound mode သည် update ပြုလုပ်မထားသော windows 10 တွင်အသုံးမပြုနိုင်ပါ။ (#6684)

### အမှားပြင်ဆင်ချက်များ

* Microsoft word တွင်စာလုံးရေများစွာပါဝင်သော documents များအား browse mode တွင်စာပိုဒ်အလိုက်ဖတ်နိုင်ရန်ပြင်စင်နေဆဲဖြစ်သည်။ (#6368)
* Microsoft Excel မှ copy ကူးယူထားသော table များကို Microsoft word တွင်ထည့်သွင်း၍ အသုံးပြုရာ၌ NVDA ဖြင့်ကောင်းစွာအထောက်အကူမပြုနိုင်သေးပါ။ (#5927)
* Microsoft Excel ၏ Protected view တွင်စာများကိုရေးသွင်းသည့်အခါ NVDA ကစားလုံးများကိုပြောပေးချင်းထက် အသံဖြင့်သာဖော်ပြသည်။ အမှန်အားဖြင့် Protected view တွင်စာများကို ရေးသွင်း၍ မရပါ။ (#6570)
* Microsoft Excel တွင် Focus mode မှ Browse mode ကို escape key ဖြင့်ပြောင်း၍ မရသေးပါ။ NVDA + space ဖြင့်သာအပြောင်းအလဲပြုလုပ်နိုင်ပါသည်။ (#6569) 
* Microsoft Excel sheet တွင်ထပ်ပေါင်းထည့်သော row နှင့် column များကို NVDA ဖြင့်မဖတ်နိုင်သေးပါ။ (#6216)
* Microsoft Excel တွင် cropped / overflowed text များကိုအသုံးပြုသည့်အခါ cell ကွက်များကို NVDA ကပိုမိုတိကျစွာပြောပြပေးနိုင်ပြီဖြစ်သည်။ (#6472)
* NVDA သည် check box တွင် read only ဖြင့်သာဖော်ပြနိုင်သည်။ (#6563)
* မည်သည့် Audio device မှချိတ်ဆက်မထားသည့်အခါ မချိတ်ဆက်ထားကြောင်းကို dialogue ဖြင့်မကြာခင်ပြနိုင်တော့မည်။ (#6289)
* Microsoft Excel တွင် ribbon များ၏ control command များကိုအသုံးပြုနိုင်ပြီဖြစ်သည်။ (#6430)
* NVDA သည် window minimize ဖြစ်နေချိန်တွင် (pane) ဟုပြောပြပါသည်။ (#6671)
* ယခုအခါ ရေးသွင်းသော စာလုံး (characters) များကို universal windows platform (UWP) နှင့် apps (Microsoft edge အပါအဝင်) အဆင့်မြင့်တင်ပြီးသော windows 10 တွင် NVDA ကစာလုံးတစ်လုံးချင်းကို ပြောပြပေးနိုင်ပါသည်။ (#6017)
* NVDA ဖြင့် mouse ရွေ့လျားခြင်းကို ကွန်ပျူတာ၏ screen များအားလုံးတွင် ရွှေ့ပြီး အသုံးပြုနိုင်သည်။ (#6598)
* Windows media player ၏ slider တွင် focus ထားပြီး ပိတ်လိုက်သောအခါ မည်သည့်အသံမှ မကြားရဘဲ တိတ်ဆိတ်သွားပါလိမ့်မည်။ (#5467)

### Developers များအတွက်ပြောင်းလဲမှုများ

* Schema အပြောင်းအလဲအတွက်လိုအပ်သော ပုံစံများနဲ့ အပြင်အဆင်များသည် ယခုအခါအလိုအလျောက် အဆင့် မြင့်တင်ပြီးဖြစ်ပါသည်။ အဆင့်မြင့်တင်မှု့ပြုလုပ်ရာတွင် အမှားပေါ်လာပါက သတိပေးချက်ထွက်ပေါ်လာမည်ဖြစ်ပြီး ပြင်ဆက်ထားမှု့များပျက်ပျယ်သွားမည်ဖြစ်ပြီး မူရင်းပြင်ဆင်မှု့ဖိုင်အား NVDA log မှ ‘Info’ အဆင့်တွင် တွေ့ရှိနိူင်မည် ဖြစ်သည်။ (#6470)

= 2016.4 =
NVDA 2016.4 သည်အထူးသဖြင့် Microsoft Edge အပါအဝင် windows 10 mail app နှင့် NVDA ၏ အချို့သော dialogue box များကိုလွယ်ကူအဆင်ပြေအောင် ဆောင်ရွက်ထားပါသည်။ 

== လုပ်ဆောင်ချက်အသစ်များ ==
* NVDA သည် စာပိုဒ်ခွဲရာတွင် ပြုလုပ်လေ့ရှိသောအမှတ်အသားများကို ယခုအခါ (tones) အသံများဖြင့်ညွှန်ပြနိုင်ပြီးဖြစ်သည်။ ဤ စနစ်ကိုအသုံးပြုနိုင်ရန်အတွက် document formatting မှ line indentation combo box တွင်ရွေးချယ်အသုံးပြုနိုင်ပါသည်။ (#5906)
* ယခုအခါ Orbit reader 20 braille display ကို NVDA နှင့်တွဲဖက်၍ အသုံးပြုနိုင်ပြီဖြစ်သည်။ (#6007)
* NVDA ၏ speech viewer ကိုကွန်ပျူတာ၏ windows တက်သည့်နှင့်တစ်ပြိုင်နက် သုံးပြုနိုင်သည့်စနစ်ကို ထည့်သွင်းထားပါသည်။ ထိုစနစ်ကို NVDA ၏ speech viewer ထဲတွင် အမှန်ခြစ်ပြုလုပ်၍ ရယူအသုံးပြုနိုင်ပါသည်။ (#5050)
* Speech viewer ကိုပြန်၍ အသုံးပြုချိန်တွင် ၎င်း၏ တည်နေရာနှင့်အကွာအဝေးအတိုင်းအတာတို့သည် နဂိုမူလအတိုင်း ပြန်ဖြစ်သွားပါမည် (#5050)
* Microsoft word ၏cross-reference ကိုHyperlinks ကဲ့သို့ NVDA ဖြင့်တွဲဖက်၍ အသုံးပြုနိုင်ပါသည်။ ၎င်းတို့ကို Hyperlinks ကဲ့သို့အသုံးပြုရမည်ဖြစ်သည်။ (#6102)
* Baun superVario 2, Baun Vario 340 နဲ့ (Humanware Brailliant to braille display)Humanware ကုမ္မဏီမှ Brailliant to braille ထုတ်ကုန်ကိုလည်း NVDA ဖြင့်တွဲဖက်အသုံးပြုနိုင်မည်ဖြစ်ပါသည်။ (#6116)
* Microsoft Edge ကိုလည်း NVDA ဖြင့်စတင်အသုံးပြုနိုင်ပါသည်။ (#6271)
* NVDA ၏ browse mode ကို windows 10 mail တွင် email ဖတ်ရှုရန်အတွက်အသုံးပြုနိုင်ပါသည်။ (#6271)
* NVDA တွင် Lithuanian ဘာသာစကားဖြင့်စတင်အသုံးပြုနိုင်ပြီဖြစ်ပါသည်။ 

### ပြောင်းလဲမှုများ

* Liblouis braille translator ကို 3.0.0 အထိအဆင့်မြင့်တင်ထားပါသည်။ (#6109, #4194, #6220, #6140)
* Add-on manager တွင် Add-on များကို disable (ပိတ်ထားခြင်း) နှင့် enable (ဖွင့်ထားခြင်း) ပြုလုပ်နိုင်သော အမိန့်ပေးခလုတ်(command key) Alt + E နှင့် Alt + D တို့ကိုထည့်သွင်းထားပါသည်။ (#6388)
* Document formatting dialogue box ကိုလည်း ထပ်မံပြင်ဆင်ထားပါသည်။ (#6317, #5548, #6342, #6343, #6349)
* Symbol pronunciation dialogue ၏ ပုံစံကိုလည်း ပြောင်းလဲထားပါသည်။ (#6348)
* Adjusted the layout of the Symbol Pronunciation dialog so the full width of the dialog is used for the symbols list. (#6101)
* Web browser များ၏ browse mode တွင် edit field အတွက် command keys (E, shit + E) နှင့် form field အတွက် (F, shift + F) တို့ကို read only edit field များတွင်လည်းအသုံးပြုနိုင်ပြီဖြစ်သည်။ (#4164)
* NVDA ၏ document formatting setting တွင် “announce formatting changes after the cursor” စာသားအစား “report formatting changes after the cursor” ဟုပြောင်းထားပြီး ပြောင်းလဲမှုသည် speech နှင့် braille နှစ်ခုလုံးအတွက်ဖြစ်သည်။ (#6336)
* NVDA welcome dialogue ၏ ပုံသဏ္ဍာန်ကိုလည်း ပြင်ဆင်ထားပါသည်။ (#6350)
* NVDA dialogue box များ၏ OK နှင့် cancel button တို့ကို dialogue box ၏ ညာဘက်တွင်ပြောင်းလဲထားပါသည်။ (#6333)
* Voice setting တွင် capital pitch change percentage (အက္ခရာစာလုံးအကြီးများအတွက် အသံအနိမ့်အမြင့် ရာခိုင်နှုန်း) ပြောင်းလဲရာတွင် ယခင်ကနံပါတ်ကီးများဖြင့်သာ အသုံးပြုနိုင်သော်လည်း ယခုအခါ arrow key များဖြင့်လည်းချိန်ညှိနိုင်ပြီဖြစ်ပါသည်။ (#6099)
* ယခုအခါ Firefox ၏ frame တွင် Iframe ကို NVDA ဖြင့်တွဲဖက်အသုံးပြုနိုင်ပါသည်။ (#6047)

### အမှားပြင်ဆင်ချက်များ

* NVDA ကိုပိတ်သည့်အချိန်တွင် speech viewer ကိုဖွင့်ထားသည့်အခါ ဖြစ်ပေါ်ခဲ့သောအဆင်မပြေမှုများကို ဖြေရှင်းပြီးဖြစ်သည်။ (#5050)
* Image maps now render as expected in browse mode in Mozilla Firefox. (#6051)
* NVDA ၏ dictionary dialogue တွင် ယခင်က enter နှိပ်လျှင်မည်သို့မှ မတုံ့ပြန်သော်လည်း ယခုအခါ ပြောင်းလဲမှုများကို သိမ်းဆည်းပေးပြီး dialogue box ပြန်လည်ပိတ်သွားပါမည်။ (#6206)
* Braille display တွင် keyboard များကိုအပြောင်းအလဲ ပြုလုပ်သည့်အခါ display တွင် message များကိုတွေ့ရပါသည်။ ဥပမာ (native input / alphanumeric, full shaped / half shaped) စသည်ဖြင့် ပြောင်းလဲမှုများ (#5892, #5893)
* Add-on ကို enable မှ disable ချက်ချင်းအပြန်အလှန်ပြုလုပ်သည့်အခါ Add-on တစ်ခု၏ အခြေအနေသည် ယခင်အခြေအနေအတိုင်း လွယ်ကူစွာပြောင်းလဲသွားမည်။ (#6299)
* Microsoft word ကိုအသုံးပြုသည့်အခါ page number နှင့် headers များကိုလွယ်ကူစွာသိနိုင်ပြီးဖြစ်သည်။ (#6004)
* ယခုအခါ mouse ကို symbol pronunciation dialogue တွင် symbol list နှင့် edit fields နှစ်ခုကြားတွင် focus ပြုလုပ်နိုင်သည်။ (#6312)
* Microsoft word ၏ browse mode တွင် element list ကိုအသုံးပြုလျှင် hyperlink နှင့်ကိုက်ညီမှုမရှိပါက အလုပ်လုပ်မှုရပ်ဆိုင်းသွားသည့်အခြေအနေကို ဖြေရှင်းပြီးဖြစ်ပါသည်။ (#5886)
* Speech viewer ကို text bar ဖြင့်ပိတ်လျှင်သော်လည်းကောင်း၊ Alt+F4 command key ဖြင့်ပိတ်လျှင်သော်လည်းကောင်း၊ speech viewer ပိတ်သွားပြီး NVDA menu အတွင်းရှိ speech viewer လည်းအမှန်ခြစ်ပျောက်သွားမည်။ (#6340)
* Web browser ၏ document အသစ်တွင် reload plugins command သည် screen review တွင် အဆင်ပြေလွယ်ကူစွာ အသုံးပြုနိုင်ပါသည်။ (#2892, #5380)
* General setting မှ ဘာသာစကားများကို ဖော်ပြရာတွင် Argonese အစရှိသည့်ဘာသာစကားများကို windows 10 တွင် list အဖြစ်မှန်ကန်စွာဖော်ပြနိုင်မည်ဖြစ်သည်။ (#6259)
* Program တစ်ခု၏ system key ဥပမာ braille display မှ tab key ကိုနှိပ်လျှင် ပြင်ဆင်ခဲ့သောဘာသာစကား setting သည် input help နှင့် input Gestures တွင်ပြောင်းလဲသွားမည်။ ယခင်က အင်္ဂလိပ်တစ်ခုထဲကိုသာ အမြဲတမ်းကိုယ်စားပြုပါသည်။ (#6212)
* NVDA ၏ language များကို general setting တွင် language များကိုပြောင်းသည့်အခါတွင် ပြောင်းလဲမှုပြီးစီးသော်လည်း NVDA ကို restart မလုပ်မချင်းအသက်မဝင်ပါ။ (#4561)
* မကြာသောအချိန်တွင် dictionary pattern field ခေတ္တရပ်ဆိုင်းသွားသည့် အခြေအနေကိုပြုပြင်မည်။ (#6412)
* အသုံးမတည့်သော driver များဖြင့်ပြုလုပ်ထားသော serial port system ပါဝင်သော braille device နှင့် NVDA ကိုချိတ်ဆက်ရာတွင်ပြသနာအနည်းငယ်ရှိနိုင်ပါသည်။ (#6462)
* Microsoft word ၏ table ထဲတွင် cell အလိုက်ရွေ့လျားသည့်အခါ numbered bullets များကိုဖတ်နိုင်မည်ဖြစ်သည်။ (#6446)
* ယခုအခါ Handy tech braille display driver ကို gestures command များကို NVDA ၏ input gesture dialogue တွင်ပေါင်းထည့်နိုင်ပါပြီဖြစ်သည်။ (#6461)
* Microsoft Excel တွင် spreadsheet ထဲတွင် enter, numpadenter ကိုနှိပ်လျှင် နောက် row တစ်ခုကိုမှန်ကန်စွာဖော်ပြနိုင်ပြီဖြစ်သည်။ (#6500)
* itune နှင့် itune store တို့တွင် browse mode ကိုအဆင်ပြေစွာအသုံးပြုနိုင်ပြီဖြစ်သည်။ (#6502)
* Chrome ကိုအခြေခံ၍ ပြုလုပ်ထားသည့် application နှင့် Mozilla Firefox 64 bit တို့တွင်လည်းအဆင်မပြေမှုများကိုလည်း ဖြေရှင်းပြီးဖြစ်သည်။ (#6497)
* Mozilla Firefox တွင် page တစ်ခုထက်ပို၍ အသုံးပြုသောအခါ browse mode အတွင်းရှိစာရေးသွင်းနိုင်သောနေရာများသည် ယခုအခါပုံမှန်အလုပ်လုပ်နေပြီဖြစ်သည်။ (#6380)

### Developers များအတွက်ပြောင်းလဲမှုများ

* (.)တွေကိုဖယ်ရှင်းနိုင်တဲ့ app modules တွေကိုယခုအခါ ထောက်ပံ့ပေးထားပါသည်။ Dots တွေကို underscores (_). များဖြင့်အစားထိုးထားပါသည်။ (#5323)
* gui.guiHelper module အသစ်မှာပါဝင်သည့် utilities များသည် wxPython GUIs များအားဖန်တီးခြင်းနှင့် အလိုအလျှောက် spacing စနစ်များအား လွယ်ကူစေရန်အတွက်ဖြစ်သည်။ ဤလုပ်ဆောင်ချက်သည် မျက်မမြင် developers များ GUIs ဖန်တီးရာတွင်ပိုမိုလွယ်ကူစေရန် ဖြစ်သည်။ (#6287)

