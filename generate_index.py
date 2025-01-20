import json
import os

# キーワード辞書の読み込み
def load_keywords(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

# カテゴライズ関数
def categorize(title, keywords):
    for category, words in keywords.items():
        if any(word.lower() in title.lower() for word in words):
            return category
    return "その他"

# インデックス生成
def generate_index(base_path, keywords):
    index = {}
    for file in os.listdir(base_path):
        if file.endswith(".md"):
            title = file.replace(".md", "")
            category = categorize(title, keywords)
            index.setdefault(category, []).append(title)

    with open(os.path.join(base_path, "INDEX.md"), "w", encoding="utf-8") as f:
        for category, pages in sorted(index.items()):
            f.write(f"## {category}\n")
            for page in sorted(pages):
                f.write(f"- [{page}]({page.replace(' ', '%20')}.md)\n")