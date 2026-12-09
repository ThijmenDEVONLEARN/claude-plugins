# lossless path shortener: absolute -> relative commands, minimal separators (for integer/1-decimal data)
import re
TOK = re.compile(r'[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?')
NARG = dict(M=2, L=2, H=1, V=1, C=6, S=4, Q=4, T=2, A=7, Z=0)
def fmt(v):
    v = round(v, 3)
    s = ('%.3f' % v).rstrip('0').rstrip('.')
    if s in ('-0', ''): s = '0'
    if s.startswith('0.'): s = s[1:]
    elif s.startswith('-0.'): s = '-' + s[2:]
    return s
def join(nums):
    out = ''
    for n in nums:
        if out and not n.startswith('-') and not (n.startswith('.') and ('.' in re.split(r'[-]', out)[-1].split(' ')[-1])):
            out += ' '
        out += n
    return out
def rel(d):
    toks = TOK.findall(d)
    i, cx, cy, sx, sy, res = 0, 0.0, 0.0, 0.0, 0.0, []
    cmd = None
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]; i += 1
            if cmd in 'Zz':
                res.append(('z', [])); cx, cy = sx, sy; continue
        n = NARG[cmd.upper()]
        a = [float(x) for x in toks[i:i + n]]; i += n
        up = cmd.upper(); absl = cmd.isupper()
        if up == 'H':
            x = a[0] if absl else cx + a[0]; res.append(('h', [x - cx])); cx = x
        elif up == 'V':
            y = a[0] if absl else cy + a[0]; res.append(('v', [y - cy])); cy = y
        elif up == 'A':
            x = a[5] if absl else cx + a[5]; y = a[6] if absl else cy + a[6]
            res.append(('a', a[:5] + [x - cx, y - cy])); cx, cy = x, y
        else:
            pts = []
            for k in range(0, n, 2):
                x = a[k] if absl else cx + a[k]; y = a[k + 1] if absl else cy + a[k + 1]
                pts += [x - cx, y - cy]
            nx, ny = cx + pts[-2], cy + pts[-1]
            if up == 'M':
                if not res:
                    res.append(('M', [nx, ny]))
                else:
                    res.append(('m', pts))
                cx, cy = nx, ny; sx, sy = nx, ny
                cmd = 'l' if cmd == 'm' else 'L'
            else:
                res.append((up.lower(), pts)); cx, cy = nx, ny
    out, last = '', None
    for c, nums in res:
        ns = [fmt(v) for v in nums]
        body = join(ns)
        if c == last and c not in 'mMz':
            sep = '' if body.startswith('-') or (body.startswith('.') and re.search(r'\.\d*$', out)) else ' '
            out += sep + body
        else:
            out += c + body
        last = c
    return out
def shrink(svg):
    def f(m):
        d = m.group(1)
        r = rel(d)
        return 'd="' + (r if len(r) < len(d) else d) + '"'
    return re.sub(r'\bd="([^"]+)"', f, svg)
if __name__ == '__main__':
    for t in ['M10 10L20 20L30 10Z', 'M52 72C50 90 47 104 46 116C47 128 49 140 52 149L83 183Q100 193 117 183Z', 'M1 1h5v5H1zM8 8l2 2']:
        print(t, '->', rel(t))
