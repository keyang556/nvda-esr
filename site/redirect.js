// Opens the page in the best match for the browser's languages. English is used if there is none.
(() => {
	const languages = LANGUAGES;
	const aliases = {
		"es-419": "es",
		"in": "id",
		"iw": "he",
		"ku": "kmr",
		"no": "nb",
		"pt": "pt-BR",
		"zh": "zh-CN",
		"zh-hans": "zh-CN",
		"zh-hant": "zh-TW",
		"zh-hant-hk": "zh-HK",
		"zh-hant-mo": "zh-HK",
		"zh-mo": "zh-HK",
	};
	const find = (tag) => aliases[tag] || languages.find((code) => code.toLowerCase() === tag);
	const match = (tag) => {
		// Try the whole tag, then remove one part at a time from the end.
		for (let parts = tag.toLowerCase().split("-"); parts.length; parts.pop()) {
			// Portuguese outside Brazil follows European Portuguese.
			if (parts.length === 1 && parts[0] === "pt" && tag.includes("-")) return "pt-PT";
			const code = find(parts.join("-"));
			if (code) return code;
		}
	};
	const code = (navigator.languages || [navigator.language]).map(match).find(Boolean) || "en";
	if (code !== "en") {
		location.replace(code + "/" + document.currentScript.dataset.page + location.hash);
	}
})();
