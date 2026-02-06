from crawler.scan_files import scan_directory
from indexer.trie import Trie
from indexer.inverted_index import InvertedIndex
from search.query_engine import QueryEngine

ROOT_DIR = "."

print("🔍 Scanning files...")
files = scan_directory(ROOT_DIR)
print(f"📂 Files indexed: {len(files)}")

trie = Trie()
inverted = InvertedIndex()

for f in files:
    trie.insert(f["name"], f["path"])

    if f["extension"] == ".txt" or f["extension"] == ".md":
        try:
            with open(f["path"], "r", errors="ignore") as file:
                inverted.add_document(f["path"], file.read())
        except:
            pass

engine = QueryEngine(trie, inverted, files)

print("\n🔎 Filename search: 'scan'")
print(engine.search_filename("scan"))

print("\n📄 Content search: 'engine'")
print(engine.search_content("engine"))

print("\n📂 Extension search: '.py'")
print(engine.search_extension(".py"))
