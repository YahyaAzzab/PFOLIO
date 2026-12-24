import urllib.request

url = 'https://mehditmimi.com/css/home-may.css?v=20261104b'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
css = urllib.request.urlopen(req).read().decode('utf-8')

# Print parts about dark mode, cards, watercolor, buttons, layout
for line in css.splitlines():
    if '@media (prefers-color-scheme: dark)' in line or 'dark' in line.lower() or 'watercolor' in line.lower() or 'card' in line.lower() or 'btn' in line.lower():
        print(line[:120])
