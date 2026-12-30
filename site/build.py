"""Builds the NVDA ESR website into the given directory. Only needs the Python standard library.

Interface text is in translations.json, and release news in news.json, newest release first.
The introduction comes from user_docs/esr-notices.json, unless translations.json has an "about" entry.
Text missing from a news translation is shown in English.
"""

import json
import re
import shutil
import sys
from html import escape
from pathlib import Path

SITE = Path(__file__).resolve().parent
BASE_URL = "https://keyang556.github.io/nvda-esr/"
REPO = "https://github.com/keyang556/nvda-esr"
WCAG_LINK = '<a href="https://www.w3.org/TR/WCAG22/" hreflang="en">WCAG 2.2</a>'
PAGES = ("index", "news", "accessibility")
RTL = {"ar", "ckb", "fa", "he", "ur"}


def load(path: Path):
	return json.loads(path.read_text(encoding="utf-8"))


def toTag(locale: str) -> str:
	"""Convert an NVDA locale name to the language tag used by browsers."""
	return {"af_ZA": "af", "nb_NO": "nb", "nn_NO": "nn"}.get(locale, locale.replace("_", "-"))


def fileName(page: str) -> str:
	return "" if page == "index" else f"{page}.html"


def inline(text: str) -> str:
	"""Escape text, and convert Markdown links."""
	return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', escape(text, quote=False))


def convertNotice(text: str) -> str:
	"""Convert the paragraphs and headings used in the ESR notices."""
	blocks = []
	for block in text.split("\n\n"):
		if block.startswith("### "):
			blocks.append(f"<h3>{inline(re.sub(r' *{#.*}$', '', block[4:]))}</h3>")
		else:
			blocks.extend(f"<p>{inline(line)}</p>" for line in block.split("\n"))
	return "\n".join(blocks)


def buildContent(page: str, locale: str, text: dict, about: list, news: list) -> str:
	report = f'<a href="{REPO}/issues">{escape(text["report"])}</a>'
	if page == "index":
		return f"""<h1>NVDA ESR</h1>
<h2>{escape(about[0])}</h2>
{convertNotice(about[1])}
<h2>{escape(text["help"])}</h2>
<ul>
<li><a href="{REPO}/discussions">{escape(text["ask"])}</a></li>
<li>{report}</li>
</ul>"""
	if page == "accessibility":
		return f"""<h1>{escape(text["accessibility"])}</h1>
<p>{escape(text["goal"]).replace("{wcag}", WCAG_LINK)}</p>
<p>{escape(text["testing"])}</p>
<p>{escape(text["barrier"])}</p>
<p>{report}</p>"""
	content = [f"<h1>{escape(text['news'])}</h1>"]
	for post in news:
		version = post["version"]
		highlights = post["highlights"].get(locale)
		# NVDA ESR 2017.3 and 2023.3 still use txt2tags for their documentation.
		changes = "changes.t2t" if version.startswith(("2017.", "2023.")) else "changes.md"
		langAttr = "" if highlights else ' lang="en" dir="ltr"'
		items = "\n".join(f"<li>{inline(i)}</li>" for i in highlights or post["highlights"]["en"])
		# Releases on GitHub link to this ID.
		content.append(f"""<article id="{version}" aria-labelledby="{version}-heading">
<h2 id="{version}-heading">NVDA ESR {version}</h2>
<p><time>{post["date"]}</time></p>
<ul{langAttr}>
{items}
</ul>
<ul>
<li><a href="{REPO}/releases/tag/release-{version}">{escape(text["download"])} {version}</a></li>
<li><a href="{REPO}/blob/release-{version}/user_docs/en/{changes}" hreflang="en">{escape(text["changelog"])}: {version}</a></li>
</ul>
</article>""")
	return "\n".join(content)


def buildPage(page: str, locale: str, translations: dict, content: str, isRoot: bool = False) -> str:
	"""Build a page.
	:param isRoot: Whether this is the page outside the language directories,
		which redirects to the visitor's language, and is in English without JavaScript.
	"""
	text = translations[locale]
	tag = toTag(locale)
	root = "" if isRoot else "../"
	home = "en/" if isRoot else "./"
	title = "NVDA ESR" if page == "index" else f"{escape(text[page])} - NVDA ESR"
	alternates = "\n".join(
		f'<link rel="alternate" hreflang="{toTag(other)}" href="{BASE_URL}{toTag(other)}/{fileName(page)}">'
		for other in translations
	)
	navigation = "\n".join(
		f'<li><a href="{home if item == "index" else (home if isRoot else "") + fileName(item)}"'
		f"{' aria-current=\"page\"' if item == page else ''}>"
		f"{escape(text['home' if item == 'index' else item])}</a></li>"
		for item in PAGES
	)
	languages = "\n".join(
		f'<li><a href="{root}{toTag(other)}/{fileName(page)}" lang="{toTag(other)}" hreflang="{toTag(other)}"'
		f' dir="{"rtl" if other in RTL else "ltr"}"{" aria-current=\"true\"" if other == locale else ""}>'
		f"{escape(translations[other]['name'])}</a></li>"
		for other in sorted(translations, key=lambda other: translations[other]["name"].casefold())
	)
	redirect = f'\n<script src="redirect.js" data-page="{fileName(page)}"></script>' if isRoot else ""
	aiNotice = f"<p>{escape(text['aiNotice'])}</p>\n" if text["aiNotice"] else ""
	return f"""<!DOCTYPE html>
<html lang="{tag}" dir="{"rtl" if locale in RTL else "ltr"}">
<head>
<meta charset="utf-8">{redirect}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{root}style.css">
<link rel="alternate" hreflang="x-default" href="{BASE_URL}{fileName(page)}">
{alternates}
</head>
<body>
<a class="skip" href="#main">{escape(text["skip"])}</a>
<header>
<p class="site-name">NVDA ESR</p>
<nav aria-label="{escape(text["menu"])}">
<ul>
{navigation}
<li><a href="{REPO}/releases">{escape(text["download"])}</a></li>
</ul>
</nav>
<nav aria-label="{escape(text["language"])}">
<details>
<summary>{escape(text["language"])}: {escape(text["name"])}</summary>
<ul>
{languages}
</ul>
</details>
</nav>
</header>
<main id="main" tabindex="-1">
{content}
</main>
<footer>
{aiNotice}<p><a href="{REPO}">GitHub: NVDA ESR</a></p>
</footer>
</body>
</html>
"""


def main(output: Path) -> None:
	translations = load(SITE / "translations.json")
	notices = load(SITE.parent / "user_docs" / "esr-notices.json")
	news = load(SITE / "news.json")
	for locale, text in translations.items():
		if missing := translations["en"].keys() - text.keys():
			raise ValueError(f"Missing translations for {locale}: {sorted(missing)}")
		directory = output / toTag(locale)
		directory.mkdir(parents=True, exist_ok=True)
		for page in PAGES:
			content = buildContent(page, locale, text, text.get("about") or notices[locale], news)
			(directory / f"{page}.html").write_text(
				buildPage(page, locale, translations, content),
				encoding="utf-8",
			)
			if locale == "en":
				(output / f"{page}.html").write_text(
					buildPage(page, locale, translations, content, isRoot=True),
					encoding="utf-8",
				)
	script = (SITE / "redirect.js").read_text(encoding="utf-8")
	tags = json.dumps([toTag(locale) for locale in translations])
	(output / "redirect.js").write_text(script.replace("LANGUAGES", tags, 1), encoding="utf-8")
	shutil.copy(SITE / "style.css", output)


if __name__ == "__main__":
	main(Path(sys.argv[1]))
