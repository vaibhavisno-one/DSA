import re
import sys
 
RXCY_RE = re.compile(r"^R(\d+)C(\d+)$")
EXCEL_RE = re.compile(r"^([A-Z]+)(\d+)$")
 
 
def col_to_letters(col: int) -> str:
    chars = []
    while col > 0:
        col -= 1
        chars.append(chr(ord("A") + (col % 26)))
        col //= 26
    return "".join(reversed(chars))
 
 
def letters_to_col(letters: str) -> int:
    col = 0
    for ch in letters:
        col = col * 26 + (ord(ch) - ord("A") + 1)
    return col
 
 
def solve() -> None:
    data = sys.stdin.read().splitlines()
    if not data:
        return
 
    n = int(data[0].strip())
    out = []
 
    for line in data[1 : 1 + n]:
        s = line.strip()
        m = RXCY_RE.match(s)
        if m:
            row, col = int(m.group(1)), int(m.group(2))
            out.append(f"{col_to_letters(col)}{row}")
        else:
            m = EXCEL_RE.match(s)
            col_letters, row = m.group(1), m.group(2)
            out.append(f"R{row}C{letters_to_col(col_letters)}")
 
    sys.stdout.write("\n".join(out) + "\n")
 
 
if __name__ == "__main__":
    solve()