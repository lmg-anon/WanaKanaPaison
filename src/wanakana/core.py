import copy
from typing import Dict, Optional
from . import constants
from .models import Node, WanaKanaOptions

def greedy_traverse(text: str, tree: Dict[str, Node]) -> str:
    """
    Traverses the tree with the given text, performing a greedy match for the longest possible conversion.
    """
    result = []
    cursor = 0
    text_len = len(text)

    while cursor < text_len:
        sub = text[cursor:]
        
        # Fallback for characters not in the tree
        if not sub or sub[0] not in tree:
            result.append(sub[0] if sub else '')
            cursor += 1
            continue

        node = tree[sub[0]]
        
        # Greedy match
        # Start with a 1-char match and extend
        last_match = node.data or sub[0]
        last_match_pos = cursor

        for i in range(1, len(sub)):
            char = sub[i]
            if char in node.children:
                node = node.children[char]
                if node.data:
                    last_match = node.data
                    last_match_pos = cursor + i
            else:
                break
        
        result.append(last_match)
        cursor = last_match_pos + 1
        
    return "".join(result)

def _add_node(node: Node, romaji: str, kana: str):
    if not romaji:
        return
    
    first_char = romaji[0]
    
    if len(romaji) == 1:
        if first_char in node.children:
            node.children[first_char].data = kana
        else:
            node.children[first_char] = Node(kana)
    else:
        if first_char not in node.children:
            node.children[first_char] = Node('')
        _add_node(node.children[first_char], romaji[1:], kana)

def _add_to_tree(tree: Dict[str, Node], mapping: list):
    for romaji, kana in mapping:
        first_char = romaji[0]
        if first_char not in tree:
            tree[first_char] = Node('')
        _add_node(tree[first_char], romaji[1:], kana)

def _build_romaji_to_kana_tree() -> Dict[str, Node]:
    tree = {}

    # Basic
    for main_key, sub_pairs in constants.BASIC_KUNREI.items():
        if len(sub_pairs) == 1 and not sub_pairs[0][0]:
            tree[main_key] = Node(sub_pairs[0][1])
        else:
            tree[main_key] = Node('')
            for romaji, kana in sub_pairs:
                tree[main_key].children[romaji] = Node(kana)

    # Special symbols
    for symbol, j_symbol in constants.SPECIAL_SYMBOLS_ROMAJI_JP:
        tree[symbol] = Node(j_symbol)

    # Yoon (e.g., tya, sya)
    _add_to_tree(tree, constants.CONSONANTS)
    for con_romaji, con_kana in constants.CONSONANTS:
        for sml_y_romaji, sml_y_kana in constants.SMALL_Y_ROMAJI_JP:
            _add_node(tree[con_romaji], sml_y_romaji, con_kana + sml_y_kana)

    # AIUEO constructions (e.g., うぃ, くぃ)
    _add_to_tree(tree, constants.AIUEO_CONSTRUCTIONS)
    for const_romaji, const_kana in constants.AIUEO_CONSTRUCTIONS:
        for vowel_romaji, vowel_kana in constants.SMALL_VOWELS:
            node_to_add_to = tree[const_romaji[0]]
            if len(const_romaji) > 1:
                node_to_add_to = node_to_add_to.children[const_romaji[1]]
            _add_node(node_to_add_to, vowel_romaji, const_kana + vowel_kana)

    # ん variations
    for expr in ["n", "n'", "xn"]:
        if len(expr) == 1:
            tree["n"].data = "ん"
        else:
            if expr[0] not in tree:
                tree[expr[0]] = Node('')
            tree[expr[0]].children[expr[1]] = Node("ん")

    # c is like k
    tree['c'] = Node('', children=copy.deepcopy(tree['k'].children))

    # Aliases
    for alias, alternative in constants.ALIASES:
        node_to_copy = tree[alternative[0]].children[alternative[1]]
        if len(alias) == 1:
            tree[alias] = copy.deepcopy(node_to_copy)
        elif len(alias) == 2:
            tree[alias[0]].children[alias[1]] = copy.deepcopy(node_to_copy)
        else:
            tree[alias[0]].children[alias[1]].children[alias[2]] = copy.deepcopy(node_to_copy)

    # x & l subtrees for small kana
    tree['x'] = Node('')
    for romaji, kana in constants.SMALL_LETTERS:
        _add_node(tree['x'], romaji, kana)
    tree['l'] = copy.deepcopy(tree['x'])

    # Special cases
    _add_to_tree(tree, constants.SPECIAL_CASES)

    # Sokuon (っ)
    def add_tsu(node):
        if node.data:
            node.data = "っ" + node.data
        for child in node.children.values():
            add_tsu(child)

    consonants_for_tsu = [c[0] for c in constants.CONSONANTS] + ['c', 'y', 'w', 'j']
    for con in consonants_for_tsu:
        if con == 'n': continue # nn is not っん
        subtree_copy = copy.deepcopy(tree[con].children)
        for node in subtree_copy.values():
            add_tsu(node)
        tree[con].children[con] = Node('', children=subtree_copy)

    return tree

def _build_kana_to_hepburn_tree() -> Dict[str, Node]:
    def build_base_tree():
        tree = {}
        for kana, roma in constants.BASIC_ROMAJI: tree[kana] = Node(roma)
        for jsym, sym in constants.SPECIAL_SYMBOLS_JP_ROMAJI: tree[jsym] = Node(sym)
        for kana, roma in constants.SMALL_Y_JP_ROMAJI: tree[kana] = Node(roma)
        for kana, roma in constants.SMALL_AIUEO: tree[kana] = Node(roma)

        for kana in constants.YOON_KANA:
            first_romaji_char = tree[kana].data[0]
            for y_kana, y_roma in constants.SMALL_Y_JP_ROMAJI:
                tree[kana].children[y_kana] = Node(first_romaji_char + y_roma)
            for y_kana, y_roma in constants.SMALL_Y_EXTRA:
                tree[kana].children[y_kana] = Node(first_romaji_char + y_roma)

        for kana, roma_base in constants.YOON_EXCEPTIONS:
            for y_kana, y_roma in constants.SMALL_Y_JP_ROMAJI:
                tree[kana].children[y_kana] = Node(roma_base + y_roma[1])
            tree[kana].children["ぃ"] = Node(roma_base + "yi")
            tree[kana].children["ぇ"] = Node(roma_base + "e")
        return tree

    tree = build_base_tree()
    tsu_children = build_base_tree()
    tree["っ"] = Node('', children=tsu_children)

    def resolve_tsu(node):
        first_letter = node.data[0]
        if first_letter in constants.SOKUON_WHITELIST:
            sokuon_mapping = constants.SOKUON_WHITELIST[first_letter]
            node.data = sokuon_mapping + node.data
        for child in node.children.values():
            resolve_tsu(child)

    for node in tree["っ"].children.values():
        resolve_tsu(node)

    for kana in constants.AMBIGUOUS_VOWELS:
        tree["ん"].children[kana] = Node("n'" + tree[kana].data)

    return tree

ROMAJI_TO_KANA_TREE = _build_romaji_to_kana_tree()
KANA_TO_HEPBURN_TREE = _build_kana_to_hepburn_tree()

def create_custom_tree(base_tree: Dict[str, Node], custom_mapping: Dict[str, str]) -> Dict[str, Node]:
    """Creates a new tree with custom mappings applied."""
    tree_copy = copy.deepcopy(base_tree)
    for key, value in custom_mapping.items():
        romaji = key.lower()
        node = tree_copy.get(romaji[0])
        if not node: continue
        
        for char in romaji[1:]:
            node = node.children.get(char)
            if not node: break
        
        if node:
            node.data = value
            
    return tree_copy

def add_obsolete_kana(base_tree: Dict[str, Node]) -> Dict[str, Node]:
    """Adds obsolete kana mappings to a tree."""
    tree_copy = copy.deepcopy(base_tree)
    for romaji, kana in constants.OBSOLETE_KANA:
        tree_copy[romaji[0]].children[romaji[1]].data = kana
    return tree_copy