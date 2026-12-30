# NVDA ESR

NVDA ESR (Extended Support Release) is an unofficial, community-maintained continuation of [NVDA 2023.3.4](https://github.com/nvaccess/nvda/tree/release-2023.3.4), intended for users who cannot migrate to newer official releases because of their operating system or architecture.

NVDA (NonVisual Desktop Access) is a free and open source screen reader for Microsoft Windows developed by [NV Access](https://www.nvaccess.org/) and the wider NVDA community. This independent project is not an official NV Access release.

This branch maintains NVDA ESR 2023.3.x for Windows 7. NVDA ESR 2025.x, for Windows 8.1 and 32-bit Windows 10, is maintained in the [master branch](https://github.com/keyang556/nvda-esr/tree/master). NVDA ESR 2017.3.x, for Windows XP and Windows Vista, is maintained in the [legacy-2017.3 branch](https://github.com/keyang556/nvda-esr/tree/legacy-2017.3).

## Which version should I use?

| Your system | Recommended version | For testing |
|---|---|---|
| 64-bit Windows 10 or 11, and Windows Server 2016 or later, which meet the requirements of NVDA 2026.1 | [Latest official NVDA](https://www.nvaccess.org/download/) | |
| Windows 8.1, 32-bit Windows 10, Windows 10 on ARM64, and Windows Server 2012 R2 | [NVDA ESR 2025.3.4](https://github.com/keyang556/nvda-esr/releases/latest) | [2025.4beta2](https://github.com/keyang556/nvda-esr/releases/tag/release-2025.4beta2) |
| Windows 7 Service Pack 1, Windows 8, Windows Server 2008 R2 Service Pack 1, and Windows Server 2012 | No stable NVDA ESR release yet | [2023.3.5beta1](https://github.com/keyang556/nvda-esr/releases/tag/release-2023.3.5beta1) |
| Windows XP, Windows Vista, Windows Server 2003, and Windows Server 2008 | No stable NVDA ESR release yet | [2017.3.1beta1](https://github.com/keyang556/nvda-esr/releases/tag/release-2017.3.1beta1) |

NVDA ESR 2025.3.4 is the latest stable release. Beta releases are for testing only, and may contain bugs. Install a beta only if you can go back to another version.

32-bit Windows XP requires Service Pack 2 or later, and Windows Vista requires Service Pack 2 and an update. See the [system requirements of NVDA ESR 2017.3.x](https://github.com/keyang556/nvda-esr/tree/legacy-2017.3#system-requirements) for details.

## System requirements

NVDA ESR 2023.3.x retains the original system requirements of NVDA 2023.3.4: 32-bit and 64-bit Windows 7 Service Pack 1, Windows 8, Windows 8.1, Windows 10 and Windows 11, and all server operating systems starting from Windows Server 2008 R2 Service Pack 1, with at least 150 MB of storage. This does not extend Microsoft's support for obsolete operating systems or guarantee that all security vulnerabilities can be fixed.

On Windows 7 and Windows Server 2008 R2, security update KB2533623 or a newer update which replaces it, such as KB3063858, must be installed. NVDA ESR uses Python 3.8, which cannot run without this update. Systems which are up to date already include it.

If your system runs Windows 8.1 or later, it meets the minimum requirements of NVDA 2024.1, and we recommend installing a newer version instead:

* The **latest official stable NVDA** from [the NV Access download page](https://www.nvaccess.org/download/), if your system meets its requirements.
* Otherwise, such as on Windows 8.1 or 32-bit Windows 10, the latest stable [NVDA ESR](https://github.com/keyang556/nvda-esr/releases/latest) based on NVDA 2025.3.3.

When this version starts on Windows 8.1 or later, it asks whether to continue and offers to open the download page for a newer version.

## Compatibility with add-ons

NVDA ESR identifies itself to add-ons and the Add-on Store as NVDA 2023.3.4. Add-ons which include binary modules compiled for Python 3.7 must be updated to work with Python 3.8.

## Maintenance scope

This is a maintenance-only project, not an alternative feature-development branch of NVDA.

* Backport security fixes and bug fixes from subsequent official NVDA releases where applicable.
* Fix bugs specific to NVDA ESR, including regressions introduced by backports.
* Preserve the original system requirements and functionality as far as possible.
* No new features, including feature requests and pull requests for functionality absent from official NVDA. New features from upstream are also outside the scope of ESR.

Issues and pull requests concerning security fixes, applicable upstream bug-fix backports, or ESR-specific bugs are welcome. For feature requests, new feature contributions, and general NVDA issues not specific to ESR, please use the [official NVDA repository](https://github.com/nvaccess/nvda). For vulnerabilities, do not publish sensitive details in a public issue; follow the [upstream security policy](https://github.com/nvaccess/nvda/security/policy) for upstream vulnerabilities.

No fixed support end date or guarantee of complete security coverage is currently announced. ESR is not a substitute for a supported operating system.

## Known issues

Some software with accessibility optimizations for official NVDA builds may not work correctly with NVDA ESR, including antivirus products such as Avast, AVG and Norton. Their self-protection or real-time protection may interfere with accessibility. Temporarily disabling the relevant protection may be necessary for troubleshooting, but reduces security. Prefer a supported accessible alternative and re-enable protection immediately after testing.

## Documentation and translations

The original NVDA 2023.3.4 documentation and translations are retained. Localized ESR notices are maintained in [user_docs/esr-notices.json](user_docs/esr-notices.json) and included when building the user guide, change log and commands quick reference. Crowdin integration is not planned in the short term.

* [NVDA ESR website](https://keyang556.github.io/nvda-esr/)
* [ESR releases](https://github.com/keyang556/nvda-esr/releases)
* [Report an ESR issue](https://github.com/keyang556/nvda-esr/issues)
* [Official NVDA support](https://www.nvaccess.org/get-help/)
* [Official NVDA source and contributions](https://github.com/nvaccess/nvda)
* [Original developer documentation](projectDocs/dev/)

## License and acknowledgements

The project retains the license of its NVDA 2023.3.4 base. See [copying.txt](copying.txt) for the full license and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for the code of conduct. Thanks to NV Access and all upstream NVDA contributors for their work.

## Status checks

* [ESR CI/CD](https://github.com/keyang556/nvda-esr/actions/workflows/testAndPublish.yml)
* [ESR CodeQL](https://github.com/keyang556/nvda-esr/actions/workflows/codeql.yml)
