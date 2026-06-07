import re, unicodedata
from typing import Tuple

def normalize(text: str) -> Tuple[str, list[int]]:
    # map norm positions -> original indices for highlighting
    idx_map = []
    out = []
    for i,ch in enumerate(text):
        if ch.isspace(): ch = " "
        ch = unicodedata.normalize("NFKC", ch)
        if re.match(r"[A-Za-z0-9 ]", ch):
            out.append(ch.lower())
            idx_map.append(i)
    # collapse spaces
    s = re.sub(r"\s+"," ", "".join(out)).strip()
    return s, idx_map