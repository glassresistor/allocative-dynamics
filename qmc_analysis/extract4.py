import re, html

t = open('qmc.html', encoding='utf-8', errors='ignore').read()
text = re.sub(r'<[^>]+>', ' ', t)
text = html.unescape(text)
text = re.sub(r'\s+', ' ', text)

# Definition 4 (QMC Hamiltonian terms) - find body occurrence
for m in re.finditer('Definition 4', text):
    seg = text[m.start():m.start()+250]
    if 'Hamiltonian' in seg or 'H ij' in seg.replace(' ', ''):
        print('=== Definition 4 ===')
        print(text[max(0, m.start()-1500):m.start()+250])
        break

# search for explicit tightness examples near end of section 3 / intro 'Why consider product states'
i = text.find('Why consider product states?')
i = text.find('Why consider product states?', i+100)
print('\n=== WHY CONSIDER PRODUCT STATES ===')
print(text[i:i+4000])
