import os
import re
root = r"c:\Users\sabar\PycharmProjects\2.basics\Computer Vision"
for name in sorted(os.listdir(root)):
    path = os.path.join(root, name)
    if os.path.isfile(path) and name.endswith('.py'):
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            text = ''.join([next(f) for _ in range(10)])
        print('---', name)
        print(text)
