"""Bettet KaTeX (JS, CSS, Schriften), HeLP-Logo und Beispielblatt in HeLP-Editor.html ein. Wiederholbar."""
import base64, json, os, re, sys
html, bsp, vendor, assets = sys.argv[1:5]
s = open(html, encoding='utf-8').read()

def b64(path):
    return base64.b64encode(open(path, 'rb').read()).decode('ascii')

css = open(os.path.join(vendor, 'katex.min.css'), encoding='utf-8').read()
def font(m):
    name = m.group(1)
    return 'src:url(data:font/woff2;base64,' + b64(os.path.join(vendor, 'fonts', name + '.woff2')) + ') format("woff2")'
css = re.sub(r'src:url\(fonts/([A-Za-z0-9_-]+)\.woff2\) format\("woff2"\)[^;}]*', font, css)
assert 'url(fonts/' not in css
js = open(os.path.join(vendor, 'katex.min.js'), encoding='utf-8').read()
assert '</script' not in js.lower()
logo = 'data:image/png;base64,' + b64(os.path.join(assets, 'logo.png'))
icon = 'data:image/png;base64,' + b64(os.path.join(assets, 'icon.png'))
beispiel = json.dumps(json.load(open(bsp, encoding='utf-8')), ensure_ascii=False).replace('</', '<\\/')

def put(name, value):
    global s
    pat = re.compile(r'/\*' + name + r'-START\*/.*?/\*' + name + r'-ENDE\*/', re.S)
    assert len(pat.findall(s)) == 1, name
    s = pat.sub(lambda m: '/*' + name + '-START*/' + value + '/*' + name + '-ENDE*/', s)

put('KATEX-CSS', css)
put('KATEX-JS', js)
put('LOGO', "'" + logo + "'")
put('ICON', "'" + icon + "'")
put('BEISPIEL', beispiel)
open(html, 'w', encoding='utf-8').write(s)
print('ok', round(len(s.encode()) / 1024), 'KB')
