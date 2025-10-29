from .models import CharacterRange

KANA_MIN = '\u3040'
KANA_MAX = '\u30ff'
PUNCTUATION_MIN = '\u3000'
PUNCTUATION_MAX = '\u303f'
CHOONPU = 'ー'
KANJI_MIN = '\u4e00'
KANJI_MAX = '\u9fa0'
ROMAJI_MIN = '\uff20'
ROMAJI_MAX = '\uff50'
JAPANESE_PUNCTUATION_MIN = '\u3000'
JAPANESE_PUNCTUATION_MAX = '\u303f'
ZENKAKU_MIN = '\uff00'
ZENKAKU_MAX = '\uffef'
ENGLISH_VOWELS = "aeiouAEIOU"
SOKUON_HIRAGANA = "っ"
SOKUON_KATAKANA = "ッ"
PROLONGED_SOUND_MARK = '\u30fc'
KANA_SLASH_DOT = '\u30fb'
HIRA_KATA_SWITCH = 0x60

HIRAGANA_CHARS = CharacterRange('\u3040', '\u309f')
KATAKANA_CHARS = CharacterRange('\u30a0', '\u30ff')
HANKAKU_KATAKANA = CharacterRange('\uff66', '\uff9f')
KANJI_CHARS = CharacterRange('\u4e00', '\u9fa0')
ZENKAKU_NUMBERS = CharacterRange('\uff10', '\uff19')
ZENKAKU_UPPERCASE_CHARS = CharacterRange('\uff21', '\uff3a')
ZENKAKU_LOWERCASE_CHARS = CharacterRange('\uff41', '\uff5a')
ZENKAKU_CURRENCY_CHARS = CharacterRange('\uffe0', '\uffee')
CJK_PUNCTUATION_CHARS = CharacterRange('\u3000', '\u303f')
ROMAJI_CHARS = CharacterRange('\u0000', '\u007f')
ZENKAKU_PUNCT_1 = CharacterRange('\uff01', '\uff0f')
ZENKAKU_PUNCT_2 = CharacterRange('\uff1a', '\uff1f')
ZENKAKU_PUNCT_3 = CharacterRange('\uff3b', '\uff3f')
ZENKAKU_PUNCT_4 = CharacterRange('\uff5b', '\uff60')
KANA_PUNCT_CHARS = CharacterRange('\uff61', '\uff65')
KATAKANA_PUNCT_CHARS = CharacterRange('\u30fb', '\u30fc')

JAPANESE_PUNCTUATION_RANGES = [
    ZENKAKU_PUNCT_1, ZENKAKU_PUNCT_2, ZENKAKU_PUNCT_3, ZENKAKU_PUNCT_4,
    ZENKAKU_CURRENCY_CHARS, CJK_PUNCTUATION_CHARS, KANA_PUNCT_CHARS,
    KATAKANA_PUNCT_CHARS
]

MACRON_CHARACTER_RANGES = [
    CharacterRange('\u0100', '\u0101'), CharacterRange('\u0112', '\u0113'),
    CharacterRange('\u012a', '\u012b'), CharacterRange('\u014C', '\u014D'),
    CharacterRange('\u016A', '\u016B')
]

KANA_CHARACTER_RANGES = [HIRAGANA_CHARS, KATAKANA_CHARS]

JAPANESE_CHARACTER_RANGES = [
    HIRAGANA_CHARS, KATAKANA_CHARS, HANKAKU_KATAKANA, KANJI_CHARS,
    ZENKAKU_NUMBERS, ZENKAKU_UPPERCASE_CHARS, ZENKAKU_LOWERCASE_CHARS,
    ZENKAKU_CURRENCY_CHARS, ZENKAKU_PUNCT_1, ZENKAKU_PUNCT_2,
    ZENKAKU_PUNCT_3, ZENKAKU_PUNCT_4, CJK_PUNCTUATION_CHARS,
    KANA_PUNCT_CHARS, KATAKANA_PUNCT_CHARS
]

BASIC_ROMAJI = [
    ("あ", "a"), ("い", "i"), ("う", "u"), ("え", "e"), ("お", "o"),
    ("か", "ka"), ("き", "ki"), ("く", "ku"), ("け", "ke"), ("こ", "ko"),
    ("さ", "sa"), ("し", "shi"), ("す", "su"), ("せ", "se"), ("そ", "so"),
    ("た", "ta"), ("ち", "chi"), ("つ", "tsu"), ("て", "te"), ("と", "to"),
    ("な", "na"), ("に", "ni"), ("ぬ", "nu"), ("ね", "ne"), ("の", "no"),
    ("は", "ha"), ("ひ", "hi"), ("ふ", "fu"), ("へ", "he"), ("ほ", "ho"),
    ("ま", "ma"), ("み", "mi"), ("む", "mu"), ("め", "me"), ("も", "mo"),
    ("ら", "ra"), ("り", "ri"), ("る", "ru"), ("れ", "re"), ("ろ", "ro"),
    ("や", "ya"), ("ゆ", "yu"), ("よ", "yo"),
    ("わ", "wa"), ("ゐ", "wi"), ("ゑ", "we"), ("を", "wo"),
    ("ん", "n"),
    ("が", "ga"), ("ぎ", "gi"), ("ぐ", "gu"), ("げ", "ge"), ("ご", "go"),
    ("ざ", "za"), ("じ", "ji"), ("ず", "zu"), ("ぜ", "ze"), ("ぞ", "zo"),
    ("だ", "da"), ("ぢ", "ji"), ("づ", "zu"), ("で", "de"), ("ど", "do"),
    ("ば", "ba"), ("び", "bi"), ("ぶ", "bu"), ("べ", "be"), ("ぼ", "bo"),
    ("ぱ", "pa"), ("ぴ", "pi"), ("ぷ", "pu"), ("ぺ", "pe"), ("ぽ", "po"),
    ("ゔぁ", "va"), ("ゔぃ", "vi"), ("ゔ", "vu"), ("ゔぇ", "ve"), ("ゔぉ", "vo")
]

SPECIAL_SYMBOLS_JP_ROMAJI = [
    ("。", "."), ("、", ","), ("：", ":"), ("・", "/"), ("！", "!"),
    ("？", "?"), ("〜", "~"), ("ー", "-"), ("「", "‘"), ("」", "’"),
    ("『", "“"), ("』", "”"), ("［", "["), ("］", "]"), ("（", "("),
    ("）", ")"), ("｛", "{"), ("｝", "}"), ("　", " ")
]

AMBIGUOUS_VOWELS = ['あ', 'い', 'う', 'え', 'お', 'や', 'ゆ', 'よ']

SMALL_Y_JP_ROMAJI = [("ゃ", "ya"), ("ゅ", "yu"), ("ょ", "yo")]
SMALL_Y_EXTRA = [("ぃ", "yi"), ("ぇ", "ye")]
SMALL_AIUEO = [("ぁ", "a"), ("ぃ", "i"), ("ぅ", "u"), ("ぇ", "e"), ("ぉ", "o")]

YOON_KANA = ["き", "に", "ひ", "み", "り", "ぎ", "び", "ぴ", "ゔ", "く", "ふ"]
YOON_EXCEPTIONS = [("し", "sh"), ("ち", "ch"), ("じ", "j"), ("ぢ", "j")]

SMALL_KANA = [
    ("っ", ""), ("ゃ", "ya"), ("ゅ", "yu"), ("ょ", "yo"),
    ("ぁ", "a"), ("ぃ", "i"), ("ぅ", "u"), ("ぇ", "e"), ("ぉ", "o")
]

KANA_AS_SYMBOL = ["ヶ", "ヵ"]

SOKUON_WHITELIST = {
    'b': 'b', 'c': 't', 'd': 'd', 'f': 'f', 'g': 'g', 'h': 'h', 'j': 'j',
    'k': 'k', 'm': 'm', 'p': 'p', 'q': 'q', 'r': 'r', 's': 's', 't': 't',
    'v': 'v', 'w': 'w', 'x': 'x', 'z': 'z'
}

BASIC_KUNREI = {
    "a": [("", "あ")], "i": [("", "い")], "u": [("", "う")], "e": [("", "え")], "o": [("", "お")],
    "k": [("a", "か"), ("i", "き"), ("u", "く"), ("e", "け"), ("o", "こ")],
    "s": [("a", "さ"), ("i", "し"), ("u", "す"), ("e", "せ"), ("o", "そ")],
    "t": [("a", "た"), ("i", "ち"), ("u", "つ"), ("e", "て"), ("o", "と")],
    "n": [("a", "な"), ("i", "に"), ("u", "ぬ"), ("e", "ね"), ("o", "の")],
    "h": [("a", "は"), ("i", "ひ"), ("u", "ふ"), ("e", "へ"), ("o", "ほ")],
    "m": [("a", "ま"), ("i", "み"), ("u", "む"), ("e", "め"), ("o", "も")],
    "y": [("a", "や"), ("u", "ゆ"), ("o", "よ")],
    "r": [("a", "ら"), ("i", "り"), ("u", "る"), ("e", "れ"), ("o", "ろ")],
    "w": [("a", "わ"), ("i", "ゐ"), ("e", "ゑ"), ("o", "を")],
    "g": [("a", "が"), ("i", "ぎ"), ("u", "ぐ"), ("e", "げ"), ("o", "ご")],
    "z": [("a", "ざ"), ("i", "じ"), ("u", "ず"), ("e", "ぜ"), ("o", "ぞ")],
    "d": [("a", "だ"), ("i", "ぢ"), ("u", "づ"), ("e", "で"), ("o", "ど")],
    "b": [("a", "ば"), ("i", "び"), ("u", "ぶ"), ("e", "べ"), ("o", "ぼ")],
    "p": [("a", "ぱ"), ("i", "ぴ"), ("u", "ぷ"), ("e", "ぺ"), ("o", "ぽ")],
    "v": [("a", "ゔぁ"), ("i", "ゔぃ"), ("u", "ゔ"), ("e", "ゔぇ"), ("o", "ゔぉ")]
}

SPECIAL_SYMBOLS_ROMAJI_JP = [
    (".", "。"), (",", "、"), (":", "："), ("/", "・"), ("!", "！"),
    ("?", "？"), ("~", "〜"), ("-", "ー"), ("‘", "「"), ("’", "」"),
    ("“", "『"), ("”", "』"), ("[", "［"), ("]", "］"), ("(", "（"),
    (")", "）"), ("{", "｛"), ("}", "｝")
]

CONSONANTS = [
    ("k", "き"), ("s", "し"), ("t", "ち"), ("n", "に"), ("h", "ひ"),
    ("m", "み"), ("r", "り"), ("g", "ぎ"), ("z", "じ"), ("d", "ぢ"),
    ("b", "び"), ("p", "ぴ"), ("v", "ゔ"), ("q", "く"), ("f", "ふ")
]

SMALL_Y_ROMAJI_JP = [("ya", "ゃ"), ("yi", "ぃ"), ("yu", "ゅ"), ("ye", "ぇ"), ("yo", "ょ")]
SMALL_VOWELS = [("a", "ぁ"), ("i", "ぃ"), ("u", "ぅ"), ("e", "ぇ"), ("o", "ぉ")]

ALIASES = [
    ("sh", "sy"), ("ch", "ty"), ("cy", "ty"), ("chy", "ty"), ("shy", "sy"),
    ("j", "zy"), ("jy", "zy"), ("shi", "si"), ("chi", "ti"), ("tsu", "tu"),
    ("ji", "zi"), ("fu", "hu")
]

SMALL_LETTERS = [
    ("tu", "っ"), ("tsu", "っ"), ("wa", "ゎ"), ("ka", "ヵ"), ("ke", "ヶ"),
    ("ca", "ヵ"), ("ce", "ヶ")
] + SMALL_VOWELS + SMALL_Y_ROMAJI_JP

SPECIAL_CASES = [
    ("yi", "い"), ("wu", "う"), ("ye", "いぇ"), ("wi", "うぃ"), ("we", "うぇ"),
    ("kwa", "くぁ"), ("whu", "う"), ("tha", "てゃ"), ("thu", "てゅ"),
    ("tho", "てょ"), ("dha", "でゃ"), ("dhu", "でゅ"), ("dho", "でょ")
]

AIUEO_CONSTRUCTIONS = [
    ("wh", "う"), ("kw", "く"), ("qw", "く"), ("q", "く"), ("gw", "ぐ"),
    ("sw", "す"), ("ts", "つ"), ("th", "て"), ("tw", "と"), ("dh", "で"),
    ("dw", "ど"), ("fw", "ふ"), ("f", "ふ")
]

OBSOLETE_KANA = [("wi", "ゐ"), ("we", "ゑ")]