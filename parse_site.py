import urllib.request
import re

req = urllib.request.Request('https://mehditmimi.com', headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req).read().decode('utf-8')

css_links = re.findall(r'<link rel="stylesheet"[^>]*href="([^"]+)"', html)
print('CSS links:', css_links)

# Let's inspect style block
styles = re.findall(r'<style>(.*?)</style>', html, re.DOTALL)
print('Style blocks found:', len(styles))
if styles:
    print('First 500 chars of CSS:', styles[0][:500])
