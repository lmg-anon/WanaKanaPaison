from dataclasses import dataclass, field
from typing import Dict, List, Any, NamedTuple

@dataclass
class CharacterRange:
    """Represents a range of characters."""
    min_char: str
    max_char: str

    def is_character_within_range(self, char: str) -> bool:
        """Checks if a character is within the defined range."""
        return self.min_char <= char <= self.max_char

class Node:
    """A node in a trie for character conversion."""
    def __init__(self, data: str = '', children: Dict[str, 'Node'] = None):
        self.data = data
        self.children = children if children is not None else {}

    def find_child(self, key: str) -> 'Node' or None:
        """Finds a child node by its key."""
        return self.children.get(key)
    
    def __repr__(self):
        return f"Node(data='{self.data}', children={list(self.children.keys())})"

class Token(NamedTuple):
    """Represents a token with a type and value."""
    type: str
    value: str

class Tokenization:
    """Holds the result of tokenizing a string."""
    def __init__(self):
        self.tokens: List[Token] = []

    @property
    def values(self) -> List[str]:
        """Returns a list of the token values."""
        return [token.value for token in self.tokens]

@dataclass
class WanaKanaOptions:
    """Options to customize WanaKana conversion behavior."""
    use_obsolete_kana: bool = False
    pass_romaji: bool = False
    convert_long_vowel_mark: bool = True
    upcase_katakana: bool = False
    ime_mode: Any = None
    romanization: str = "hepburn"
    custom_kana_mapping: Dict[str, str] = field(default_factory=dict)
    #custom_romaji_mapping: Dict[str, str] = field(default_factory=dict)