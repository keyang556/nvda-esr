###
#This file is a part of the NVDA project.
#URL: http://www.nvda-project.org/
#Copyright 2010 James Teh <jamie@jantrid.net>.
#This program is free software: you can redistribute it and/or modify
#it under the terms of the GNU General Public License version 2.0, as published by
#the Free Software Foundation.
#This program is distributed in the hope that it will be useful,
#but WITHOUT ANY WARRANTY; without even the implied warranty of
#MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
#This license can be found at:
#http://www.gnu.org/licenses/old-licenses/gpl-2.0.html
###

import html
import json
import os
import re


def _inlineToHtml(text: str) -> str:
	"""Convert a line of a notice, in which links are the only supported markup."""
	return re.sub(
		r"\[([^\]]+)\]\((\S+?)\)",
		r'<A HREF="\2" target="_blank">\1</A>',
		html.escape(text, quote=False)
	)


def _getEsrNotice(noticesPath: str, lang: str) -> str:
	"""Get the localized description of NVDA ESR as HTML."""
	with open(noticesPath, encoding="utf-8") as noticesFile:
		notices = json.load(noticesFile)
	heading, body = notices.get(lang, notices["en"])
	output = [f'<H2 id="AboutNVDAESR">{_inlineToHtml(heading)}</H2>']
	for block in body.split("\n\n"):
		subHeading = re.match(r"^### (.*?) \{#(\w+)\}$", block)
		if subHeading:
			output.append(f'<H3 id="{subHeading[2]}">{_inlineToHtml(subHeading[1])}</H3>')
		else:
			output.append(f"<P>\n{_inlineToHtml(block)}\n</P>")
	return "\n".join(output)


def _addEsrNotice(htmlPath: str) -> None:
	"""Insert the localized description of NVDA ESR after the title of a document in user_docs."""
	langDir = os.path.dirname(os.path.abspath(htmlPath))
	noticesPath = os.path.join(os.path.dirname(langDir), "esr-notices.json")
	if not os.path.isfile(noticesPath):
		# Not a document for users, such as the developer guide.
		return
	notice = _getEsrNotice(noticesPath, os.path.basename(langDir))
	with open(htmlPath, encoding="utf-8", newline="") as htmlFile:
		content = htmlFile.read()
	content, count = re.subn(r"</CENTER>", lambda m: f"{m[0]}\n{notice}", content, count=1, flags=re.IGNORECASE)
	if not count:
		raise RuntimeError(f"No title in {htmlPath}")
	with open(htmlPath, "w", encoding="utf-8", newline="") as htmlFile:
		htmlFile.write(content)


def txt2tags_actionFunc(target,source,env):
	import txt2tags
	txt2tags.exec_command_line([str(source[0])])
	_addEsrNotice(str(target[0]))

def exists(env):
	try:
		import txt2tags
		return True
	except ImportError:
		return False

def generate(env):
	env['BUILDERS']['txt2tags']=env.Builder(
		action=env.Action(txt2tags_actionFunc,lambda t,s,e: 'Converting %s to html'%s[0].path),
		suffix='.html',
		src_suffix='.t2t'
	)
