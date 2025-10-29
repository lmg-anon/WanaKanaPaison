<div align='center'>

![crabigator gif](https://i.imgur.com/eX8vwWr.gif)

</div>

<div align='center'>
<h1>ワナカナ ↔️ WanaKana ↔️ わなかな</h1>
</div>

## 🐊🦀 Basic Overview

`WanaKanaPaison` is a utility library for converting Japanese characters to the Latin ones and detecting the Japanese language in a given input. The Python version is ported from the C# library <a href="https://github.com/Jialin-Dai/WanaKanaShaapu" title="WanaKanaShaapu">WanaKanaShaapu</a>, which itself is a port of <a href="https://github.com/wanikani/wanakana" title="wanakana">WanaKana JS</a> v5.0.0.

## 🐊🦀 Original Documentation

[WanaKana API Documentation](https://wanakana.com/docs/global.html)

## 🐊🦀 Differences in Implementation

| Method | WanaKana JS | WanaKanaPaison |
| --- | --- | --- |
| `isMixed` | `isMixed(input, { passKanji: true })` | `is_mixed(input, pass_kanji=True)` |
| `stripOkurigana` | `stripOkurigana(input, { leading: false, matchKanji: '' })` | `strip_okurigana(input, leading=False, match_kanji='')` |
| `tokenize` | 1. `tokenize(input, { detailed: true, compact: false })` <br> 2. Returns either a string array or an object | 1. `tokenize(input, compact=False)` <br> 2. Returns `Tokenization` object |