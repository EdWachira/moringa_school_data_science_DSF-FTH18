"""
Stripping
This means removing unwanted characters(usually spaces) from the beginning and/or the end of
 a string 
Python provides 3 in-built methods for stripping:
i. strip(): Removes from both sides
ii. lstrip() : Removes from the left [l means left; start]
iii. rstrip() : Removes from the right [r means right; end]


"""
text = ' Karen'
print(text)
print(text.lstrip())

text2 = 'Kirui '
print(text2.rstrip())

text3 = '#Moringa#'
print(text3)
print(text3.strip('#'))

text4 = 'Moringa School'
print(text4)
print(text4.strip(' ')) # only works at the end or beginning

"""
Split
The process of breaking a string into smaller parts or pieces(words) based on a separator
"""
name = "Moringa School"
print(name)
print(name.split())

# use a split function: (individual words)
print(text4.split())

# replace fn: [easier than join]
print(text4)
print(text4.replace(' ',''))

# using both join and split:
print(''.join(text4.split()))

text5 = "My name is Miriam"

# replace:
print(text5)
print(text5.replace(' ',''))

# join:
print(text5)
print(''.join(text5.split()))

# Examples of splitting:
name = "Moringa School"
print(name)
print(name.split()) # white space is the default separator in Python
print(type(name.split()))

date1 = '24-03-2026'
date2 = '24/03/2026'

# splitting the first date:
print(date1)
print(date1.split('-'))

# date 2:
print(date2)
print(date2.split('/'))

# split using a character:
sentence = "This is Francis' idea"
print(sentence)
print(sentence.split('Francis'))

# Split into 3 parts:
print(sentence.split(" ",2)) # remove only two white spaces, out of the three

# Assignment:
date3 = '24-03/2026'
# Go through dictionaries, file handling and logging, libraries and functions