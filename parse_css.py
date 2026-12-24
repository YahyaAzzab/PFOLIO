import urllib.request

url = 'https://mehditmimi.com/css/home-may.css?v=20261104b'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
css = urllib.request.urlopen(req).read().decode('utf-8')
print('CSS length:', len(css))
print(css[:1500])
