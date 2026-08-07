#xml - extensible markup language- used to store and transport the data whereas html is used to display
import xml.etree.ElementTree as ET
data='''<person>
<person>
<name> preet</name>
<phone type="intl">
7458125865
</phone>
<email hide="yes"/>
</person>'''

tree=ET.fromstring(data)
print("Name:", tree.find('name').text)
print('Attr:', tree.find('email').get('hide'))