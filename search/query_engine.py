class QueryEngine:
    def __init__(self, trie, inverted, files):
        self.trie = trie
        self.inverted = inverted
        self.files = files

    def search_filename(self, prefix):
        return self.trie.search_prefix(prefix)

    def search_content(self, keyword):
        return self.inverted.search(keyword)

    def search_extension(self, ext):
        return [
            f["path"] for f in self.files
            if f["extension"] == ext
        ]
