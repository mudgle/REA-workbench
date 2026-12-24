"""Remove comments from the shipped web app (JS / CSS / HTML).

Only text outside string literals is touched, so URLs (https://...), regex
literals and quoted slashes survive. Newlines inside block comments are kept so
line numbers stay useful.
"""

def strip_js(src):
    out = []
    i, n = 0, len(src)
    state = None
    last = ""            # last significant character
    last_word = ""       # last significant identifier
    REGEX_PREV = set("=([{,:;!&|?+-*%^~<>")
    KEYWORDS = {"return", "typeof", "case", "in", "of", "new", "delete", "void",
                "throw", "else", "do", "instanceof", "yield", "await"}

    def regex_allowed():
        if not last:
            return True
        if last in REGEX_PREV:
            return True
        return last_word in KEYWORDS

    while i < n:
        c = src[i]
        if state is None:
            if c == "/" and i + 1 < n and src[i + 1] == "/":
                j = src.find("\n", i)
                i = n if j < 0 else j
                continue
            if c == "/" and i + 1 < n and src[i + 1] == "*":
                j = src.find("*/", i + 2)
                body = src[i:j + 2] if j >= 0 else src[i:]
                out.append("\n" * body.count("\n"))
                i = n if j < 0 else j + 2
                continue
            if c == "/" and regex_allowed():
                # regex literal: copy through the closing slash + flags
                out.append(c); i += 1
                in_class = False
                while i < n:
                    ch = src[i]; out.append(ch)
                    if ch == "\\" and i + 1 < n:
                        out.append(src[i + 1]); i += 2; continue
                    if ch == "[":
                        in_class = True
                    elif ch == "]":
                        in_class = False
                    elif ch == "/" and not in_class:
                        i += 1
                        break
                    i += 1
                while i < n and (src[i].isalpha()):
                    out.append(src[i]); i += 1
                last = "/"; last_word = ""
                continue
            if c in "'\"`":
                state = c
            if not c.isspace():
                if c.isalnum() or c in "_$":
                    word = ""
                    while i < n and (src[i].isalnum() or src[i] in "_$"):
                        word += src[i]; out.append(src[i]); i += 1
                    last = word[-1]; last_word = word
                    continue
                last = c
                last_word = ""
            out.append(c)
            i += 1
            continue
        out.append(c)
        if c == "\\" and i + 1 < n:
            out.append(src[i + 1])
            i += 2
            continue
        if c == state:
            state = None
            last = c; last_word = ""
        i += 1
    return "".join(out)


def strip_css(src):
    out = []
    i, n = 0, len(src)
    state = None
    while i < n:
        c = src[i]
        if state is None:
            if c == "/" and i + 1 < n and src[i + 1] == "*":
                j = src.find("*/", i + 2)
                body = src[i:j + 2] if j >= 0 else src[i:]
                out.append("\n" * body.count("\n"))
                i = n if j < 0 else j + 2
                continue
            if c in "'\"":
                state = c
            out.append(c)
            i += 1
            continue
        out.append(c)
        if c == "\\" and i + 1 < n:
            out.append(src[i + 1]); i += 2; continue
        if c == state:
            state = None
        i += 1
    return "".join(out)


def strip_html(src):
    import re
    # <!-- ... --> comments (not conditional comments; the app has none)
    src = re.sub(r"<!--(?!\[if).*?-->", "", src, flags=re.S)

    def scripts(m):
        attrs, body = m.group(1), m.group(2)
        return "<script" + attrs + ">" + strip_js(body) + "</script>"

    def styles(m):
        attrs, body = m.group(1), m.group(2)
        return "<style" + attrs + ">" + strip_css(body) + "</style>"

    src = re.sub(r"<script([^>]*)>(.*?)</script>", scripts, src, flags=re.S | re.I)
    src = re.sub(r"<style([^>]*)>(.*?)</style>", styles, src, flags=re.S | re.I)
    return src
