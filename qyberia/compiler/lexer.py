import re
TOKEN = re.compile(r"\s*(?:(//[^\n]*|#[^\n]*)|([A-Za-z_][A-Za-z_0-9]*)|(\d+)|([,;]))")
def tokenize(source: str):
    tokens=[]; pos=0
    while pos < len(source):
        if source[pos:].strip() == '': break
        match=TOKEN.match(source,pos)
        if not match: raise SyntaxError(f"Unexpected character at offset {pos}")
        pos=match.end()
        if match.group(1): continue
        tokens.append(next(x for x in match.groups()[1:] if x is not None))
    return tokens
