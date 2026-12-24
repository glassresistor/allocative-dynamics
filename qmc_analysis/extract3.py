import re, html

t = open('qmc.html', encoding='utf-8', errors='ignore').read()
text = re.sub(r'<[^>]+>', ' ', t)
text = html.unescape(text)
text = re.sub(r'\s+', ' ', text)

i = text.find('2 Preliminaries')
i = text.find('Problem Statement', i + 100)   # body occurrence, not TOC
print('=== PROBLEM STATEMENT ===')
print(text[i:i+3500])

j = text.find('Approximability of QMC using product states')
j = text.find('Approximability of QMC using product states', j + 100)
print('\n=== APPROXIMABILITY OF QMC USING PRODUCT STATES ===')
print(text[j:j+4500])
