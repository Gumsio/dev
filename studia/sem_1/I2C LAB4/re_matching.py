import re
text = 'The rain in Spain falls mainly in the plain. In Spain, in the plain, there is no pain.'

#a)
print(re.findall('Spain', text), len(re.findall('Spain', text)))

#b)
ain_words = []
for word in re.split('\s', text):
    word = re.sub('[,.]', '', word)
    if re.search('ain$', word): 
        ain_words.append(word)
print(ain_words)

#c)
string = []
for word in re.split('\s', text):
    comma = ''
    if re.search('[,]', word):
        word = word.rstrip(',')
        comma = ','
    if word == 'Spain':
        word = 'Italy'
    elif word == 'rain':
        word = 'snow'
    word += comma
    string.append(word)
print(' '.join(string))

#d)
words = []
for word in re.split('\s', text):
    word = re.sub('[,.]', '', word)
    if word.lower not in words:
        words.append(word.lower)
print(words)
        



