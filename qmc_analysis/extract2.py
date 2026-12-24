import re, html

t = open('qmc.html', encoding='utf-8', errors='ignore').read()
text = re.sub(r'<[^>]+>', ' ', t)
text = html.unescape(text)
text = re.sub(r'\s+', ' ', text)

# Section 4.3 onward: after Theorem 3 proof, look for optimality/lower-bound discussion
i = text.find('Proof of Theorem 3')
print(text[i:i+9000])
