"""Minimal parser for the me7-logger mapsigs flow-YAML subset."""
import re, os, json

class P:
    def __init__(self, s):
        self.s = s; self.i = 0
    def ws(self):
        while self.i < len(self.s) and self.s[self.i] in ' \t\r\n':
            self.i += 1
    def parse(self):
        self.ws()
        if self.s[self.i] == '{':
            return self.map()
        if self.s[self.i] == '[':
            return self.seq()
        return self.scalar()
    def map(self):
        assert self.s[self.i] == '{'
        self.i += 1
        d = {}
        while True:
            self.ws()
            if self.s[self.i] == '}':
                self.i += 1
                return d
            k = self.scalar(stop=':')
            self.ws()
            assert self.s[self.i] == ':'
            self.i += 1
            self.ws()
            v = self.parse()
            d[k] = v
            self.ws()
            if self.s[self.i] == ',':
                self.i += 1
    def seq(self):
        assert self.s[self.i] == '['
        self.i += 1
        out = []
        while True:
            self.ws()
            if self.s[self.i] == ']':
                self.i += 1
                return out
            out.append(self.parse())
            self.ws()
            if self.s[self.i] == ',':
                self.i += 1
    def scalar(self, stop=None):
        self.ws()
        if self.i < len(self.s) and self.s[self.i] in '\'"':
            q = self.s[self.i]; self.i += 1
            j = self.i
            while self.s[j] != q:
                j += 1
            val = self.s[self.i:j]
            self.i = j + 1
            return val
        j = self.i
        stopchars = ',}]' + (stop or '')
        while j < len(self.s) and self.s[j] not in stopchars:
            j += 1
        val = self.s[self.i:j].strip()
        self.i = j
        return val

def load_rows(path):
    rows = []
    for line in open(path, encoding='utf-8', errors='replace'):
        t = line.strip()
        if not t.startswith('- '):
            continue
        body = t[2:].strip()
        try:
            d = P(body).parse()
        except Exception as e:
            print('parse fail', path, body[:60], e)
            continue
        if isinstance(d, dict):
            d['_src'] = os.path.basename(path)
            rows.append(d)
    return rows

if __name__ == '__main__':
    import glob
    tot = 0
    for f in sorted(glob.glob(r'C:\REA\me71\work\gh\config\*.yaml')):
        r = load_rows(f)
        tot += len(r)
        print(f'{len(r):5d}  {os.path.basename(f)}')
    print('total', tot)
