import re
from collections import defaultdict

class InvertedIndex:
    def __init__(self):
        self.index = defaultdict(set)

    def add_document(self, path, content):
        words = re.findall(r'\w+', content.lower())
        for word in words:
            self.index[word].add(path)

    def search(self, keyword):
        return list(self.index.get(keyword.lower(), []))
