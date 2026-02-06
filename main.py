from crawler.scan_files import scan_directory
from indexer.trie import Trie

ROOT_DIR = "."

print("🔍 Scanning files...")
files = scan_directory(ROOT_DIR)

print(f"📂 Total files found: {len(files)}")

# Build Trie
trie = Trie()
for f in files:
    trie.insert(f["name"], f["path"])

# Test filename search
print("\n🔎 Filename prefix search: 'ma'")
results = trie.search_prefix("ma")

for r in results:
    print(r)
