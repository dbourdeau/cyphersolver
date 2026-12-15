import json, os, re, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from parse import words
def load_key(path=None):
    return {int(k):v for k,v in json.load(open(path or os.path.join(os.path.dirname(HERE),'KEY.json')))['letters'].items()}
def decode_file(path, key):
    """Renvoie la liste des segments-lettres décodés (les renvois-mots sont des coupures)."""
    return [''.join(key.get(c,'?') for c in s) for lid,k,s in words(path) if k=='L']
