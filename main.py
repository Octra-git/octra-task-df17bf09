import urllib.request
import xml.etree.ElementTree as ET

url = 'https://www.cbr.ru/scripts/XML_daily.asp'
with urllib.request.urlopen(url) as response:
    root = ET.fromstring(response.read())
for valute in root.findall('Valute'):
    if valute.find('CharCode').text == 'USD':
        print(valute.find('Value').text.replace(',', '.'))
        break
