"""
f=open(r"C:\Users\Prateek\OneDrive\Desktop\demo.txt")
print(f.read())
print(f.read()) #read 3 char of line
print(f.readline())#read first line
print(f.readline())#read 2nd line
f.close()
"""
"""
#to open the file we can use with keyword
with open("C:\Users\Prateek\OneDrive\Desktop\demo.txt") as f:
    print(f.read())
"""

#line count in a file
"""
file=open("demo.txt")
count=0
for line in file:
    count=count+1;
print ("line count", count)
"""
"""
file=open("demo.txt")
for line in file:
    line=line.rstrip() #using rstrip coz there will be two \n one of this line and another of print hence we remove one of \n using rstrip
print(line)
"""

#handling wrong files name using try nd except to avoid traceback
"""
fname= input("enter the file name ")
try:
    fhand=open(fname)
except:
    print("file cannot be opened", fname)
    quit()#stop exceution due to error

count=0
for line in fhand:
    if line startwith("subject"):
       count=count+1
print(count)
"""

#APPEND  and reading file
"""
with open("demo.txt", "a") as f:
    f.write("new content")
with open("demo.txt")as f:
    print(f.read())

#creating new file
f=open("myfile.txt","x")
"""

#to remove the file
import os
os.remove("demo.txt")

#to check if file exist and then delete
import os
if os.path.exists("demo.txt"):
    os.remove("demofile.txt")
else:
    print("file does not exist")
