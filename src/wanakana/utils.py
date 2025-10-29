import re
from typing import Optional
from . import constants
from . import core
from .models import WanaKanaOptions, Tokenization, Token

def is_hiragana(text: str) -> bool:
    """Tests if `text` is hiragana."""
    if not text:
        return False
    return all(constants.HIRAGANA_CHARS.is_character_within_range(c) or c == constants.CHOONPU for c in text)

def is_katakana(text: str) -> bool:
    """Tests if `text` is katakana."""
    if not text:
        return False
    return all(constants.KATAKANA_CHARS.is_character_within_range(c) for c in text)

def is_kana(text: str) -> bool:
    """Tests if `text` is kana (hiragana or katakana)."""
    if not text:
        return False
    return all(is_hiragana(c) or is_katakana(c) for c in text)

def is_kanji(text: str) -> bool:
    """Tests if `text` is kanji."""
    if not text:
        return False
    return all(constants.KANJI_CHARS.is_character_within_range(c) for c in text)

def is_japanese(text: str, allowed: Optional[str] = None) -> bool:
    """Tests if `text` only includes kanji, kana, zenkaku numbers, or ja punctuation/symbols."""
    if allowed:
        text = re.sub(allowed, '', text)
    if not text:
        return True
    return all(any(r.is_character_within_range(c) for r in constants.JAPANESE_CHARACTER_RANGES) for c in text)

def is_macron(char: str) -> bool:
    """Tests if a character is a macron."""
    return any(r.is_character_within_range(char) for r in constants.MACRON_CHARACTER_RANGES)

def is_romaji(text: str, allowed: Optional[str] = None) -> bool:
    """Tests if `text` is romaji."""
    if not text:
        return False
    if allowed:
        text = re.sub(allowed, '', text)
    return all(constants.ROMAJI_CHARS.is_character_within_range(c) or is_macron(c) for c in text)

def is_mixed(text: str, pass_kanji: bool = True) -> bool:
    """Tests if `text` contains a mix of romaji and kana."""
    has_romaji = any(is_romaji(c) for c in text)
    has_kana = any(is_kana(c) for c in text)
    
    if not pass_kanji and any(is_kanji(c) for c in text):
        return False
        
    return has_romaji and has_kana

def katakana_to_hiragana(text: str, options: Optional[WanaKanaOptions] = None, is_destination_romaji: bool = False) -> str:
    """Converts katakana to hiragana."""
    result = []
    options = options or WanaKanaOptions()
    
    for i, char in enumerate(text):
        is_previous_char_hiragana = i > 0 and is_hiragana(text[i-1])
        is_char_initial_long_dash = i == 0 and char == constants.CHOONPU

        if char == constants.CHOONPU and not is_previous_char_hiragana and not is_char_initial_long_dash:
            # Handle long vowel mark (choonpu)
            if i > 0 and options.convert_long_vowel_mark:
                prev_char = result[-1]
                if is_kana(prev_char):
                    syllable = core.KANA_TO_HEPBURN_TREE.get(prev_char)
                    if syllable and syllable.data:
                        long_vowel = syllable.data[-1]
                        long_vowel_kana_node = core.ROMAJI_TO_KANA_TREE.get(long_vowel)
                        if long_vowel_kana_node and long_vowel_kana_node.data:
                            long_vowel_kana = long_vowel_kana_node.data
                            result.append('う' if long_vowel_kana == 'お' else long_vowel_kana)
                        else:
                            result.append(char)
                    else:
                        result.append(char)
                else:
                    result.append(char)
            else:
                result.append(char)
        elif is_katakana(char) and char != constants.CHOONPU and char not in constants.KANA_AS_SYMBOL:
            result.append(chr(ord(char) - constants.HIRA_KATA_SWITCH))
        else:
            result.append(char)
            
    return "".join(result)

def hiragana_to_katakana(text: str) -> str:
    """Converts hiragana to katakana."""
    return "".join([
        chr(ord(c) + constants.HIRA_KATA_SWITCH)
        if is_hiragana(c) and c != constants.PROLONGED_SOUND_MARK and c != constants.KANA_SLASH_DOT
        else c
        for c in text
    ])

def get_token_type(char: str, previous_type: str, compact: bool) -> str:
    """Determines the token type of a character."""
    if compact:
        if is_japanese(char) and (char.isalpha() or char.isspace()):
            return "ja"
        if char.isascii() and (char.isalpha() or char.isspace()):
            return "en"
        return "other"

    if char == constants.CHOONPU:
        return "katakana" if previous_type == "katakana" else "hiragana"
    if is_kanji(char): return "kanji"
    if is_hiragana(char): return "hiragana"
    if is_katakana(char): return "katakana"
    if char.isspace(): return "space"
    if constants.ZENKAKU_NUMBERS.is_character_within_range(char): return "japaneseNumeral"
    if is_japanese(char) and not char.isalnum(): return "japanesePunctuation"
    if is_japanese(char): return "ja"
    if char.isascii() and char.isalpha(): return "en"
    if char.isascii() and char.isdigit(): return "englishNumeral"
    if char.isascii() and not char.isalnum() and not char.isspace(): return "englishPunctuation"
    return "other"

def slice_input(text: str) -> list[str]:
    """Slices input into chunks of same-case characters for mixed-case conversion."""
    result = []
    temp = ""
    if not text:
        return []
        
    for i in range(len(text) - 1):
        curr, next_char = text[i], text[i+1]
        if (curr.islower() and next_char.islower()) or \
           (curr.isupper() and next_char.isupper()) or \
           curr.isspace():
            temp += curr
        else:
            temp += curr
            if len(temp) == 1 and temp not in constants.ENGLISH_VOWELS:
                temp = temp.lower()
                continue
            result.append(temp)
            temp = ""
            
    temp += text[-1]
    result.append(temp)
    return result

def strip_okurigana(text: str, leading: bool = False, match_kanji: Optional[str] = None) -> str:
    """Strips okurigana from a string."""
    if not text or not is_japanese(text):
        return text

    if (leading and not is_kana(text[0])) or \
       (not leading and not is_kana(text[-1])):
        return text

    if match_kanji and not any(is_kanji(c) for c in match_kanji):
        return text
    
    if not match_kanji and is_kana(text):
        return text

    source = match_kanji or text
    
    okurigana = ""
    if leading:
        for char in source:
            if not is_kanji(char):
                okurigana += char
            else:
                break
        return re.sub(f"^{re.escape(okurigana)}", "", text)
    else:
        for char in reversed(source):
            if not is_kanji(char):
                okurigana = char + okurigana
            else:
                break
        return re.sub(f"{re.escape(okurigana)}$", "", text)