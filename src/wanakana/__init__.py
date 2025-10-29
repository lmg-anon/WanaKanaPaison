from typing import Optional
from .models import WanaKanaOptions, Tokenization, Token
from . import utils
from . import core

def to_kana(text: str, **kwargs) -> str:
    """
    Converts Romaji to Kana. Lowercase text will result in Hiragana and uppercase text will result in Katakana.
    
    Args:
        text: The string to convert.
        options: Configuration options.
    
    Returns:
        The converted string.
    """
    options = WanaKanaOptions(**kwargs)
    
    tree = core.ROMAJI_TO_KANA_TREE
    if options.custom_kana_mapping:
        tree = core.create_custom_tree(tree, options.custom_kana_mapping)
    if options.use_obsolete_kana:
        tree = core.add_obsolete_kana(tree)

    if any(c.isupper() for c in text):
        sliced_input = utils.slice_input(text)
        converted = []
        for s in sliced_input:
            if any(c.isupper() for c in s) and not any(k in s for k in options.custom_kana_mapping):
                hiragana_slice = core.greedy_traverse(s.lower(), tree)
                converted.append(utils.hiragana_to_katakana(hiragana_slice))
            else:
                converted.append(core.greedy_traverse(s, tree))
        return "".join(converted)

    return core.greedy_traverse(text, tree)

def to_hiragana(text: str, **kwargs) -> str:
    """
    Converts input to Hiragana.
    
    Args:
        text: The string to convert.
        options: Configuration options.
    
    Returns:
        The converted string in Hiragana.
    """
    options = WanaKanaOptions(**kwargs)
    if options.pass_romaji:
        return utils.katakana_to_hiragana(text, options)
    
    if utils.is_mixed(text) or utils.is_romaji(text):
        return to_kana(text.lower(), **kwargs)
        
    return utils.katakana_to_hiragana(text, options)

def to_katakana(text: str, **kwargs) -> str:
    """
    Converts input to Katakana.
    
    Args:
        text: The string to convert.
        options: Configuration options.
    
    Returns:
        The converted string in Katakana.
    """
    options = WanaKanaOptions(**kwargs)
    if options.pass_romaji:
        return utils.hiragana_to_katakana(text)
        
    if utils.is_mixed(text) or utils.is_romaji(text):
        hiragana = to_kana(text.lower(), **kwargs)
        return utils.hiragana_to_katakana(hiragana)
        
    return utils.hiragana_to_katakana(text)

def to_romaji(text: str, **kwargs) -> str:
    """
    Converts Kana to Romaji.
    
    Args:
        text: The string to convert.
        options: Configuration options.
    
    Returns:
        The converted string in Romaji.
    """
    options = WanaKanaOptions(**kwargs)
    if options.romanization != "hepburn":
        return text # It returns the original string if the option is not "hepburn"

    tree = core.KANA_TO_HEPBURN_TREE

    if options.upcase_katakana:
        tokens = tokenize(text).tokens
        result = []
        for token in tokens:
            if token.type == "katakana":
                hiragana_val = utils.katakana_to_hiragana(token.value, options, is_destination_romaji=True)
                result.append(core.greedy_traverse(hiragana_val, tree).upper())
            else:
                result.append(core.greedy_traverse(token.value, tree))
        return "".join(result)

    hiragana_text = utils.katakana_to_hiragana(text, options, is_destination_romaji=True)
    return core.greedy_traverse(hiragana_text, tree)

def tokenize(text: str, compact: bool = False) -> Tokenization:
    """
    Splits input into tokens of different character types.
    
    Args:
        text: The string to tokenize.
        compact: If True, combines some same-language tokens.
    
    Returns:
        A Tokenization object containing the list of tokens.
    """
    tokenization = Tokenization()
    if not text:
        return tokenization

    current_type = ""
    previous_type = ""
    token_value = ""

    for char in text:
        current_type = utils.get_token_type(char, previous_type, compact)
        if not previous_type or current_type == previous_type:
            token_value += char
        else:
            if compact and char.isspace() and previous_type in ("en", "ja"):
                token_value += char
                continue
            tokenization.tokens.append(Token(previous_type, token_value))
            token_value = char
        previous_type = current_type
    
    tokenization.tokens.append(Token(current_type, token_value))
    return tokenization

from .utils import (
    is_hiragana,
    is_katakana,
    is_kana,
    is_kanji,
    is_japanese,
    is_romaji,
    is_mixed,
    strip_okurigana
)
