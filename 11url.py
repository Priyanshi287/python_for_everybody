#urllib is a library that is used to import the url website and download the data; for socket  and http communication better
import urllib.request, urllib.parse, urllib.error
fhand=urllib.request.urlopen("https://www.w3schools.com/python/")
for line in fhand:
    print(line.decode().strip())