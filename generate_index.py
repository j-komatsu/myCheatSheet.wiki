import os
import json

# キーワードリストをロード
def load_keywords(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)

# Wiki フォルダ内の .md ファイルをリストアップ
def list_wiki_files(wiki_path):
    return [f for f in os.listdir(wiki_path) if f.endswith(".md")]

# カテゴリごとにファイルを振り分ける
def categorize_files(wiki_files, keywords):
    categorized = {category: [] for category in keywords}
    uncategorized = []

    for file in wiki_files:
        file_name = file.replace(".md", "")  # .md を削除
        matched = False
        for category, words in keywords.items():
            if any(word.lower() in file_name.lower() for word in words):
                categorized[category].append(file_name)
                matched = True
                break
        if not matched:
            uncategorized.append(file_name)

    return categorized, uncategorized

# INDEX.md を作成
def generate_index(categorized_files, uncategorized, index_md_path):
    with open(index_md_path, "w", encoding="utf-8") as f:
        f.write("# 📌 Wiki Index\n\n")

        for category, files in categorized_files.items():
            if files:
                f.write(f"## {category}\n")
                for file in sorted(files):
                    f.write(f"- [{file}](./{file})\n")  # .md を削除した名前を使用
                f.write("\n")

        if uncategorized:
            f.write("## 未分類\n")
            for file in sorted(uncategorized):
                f.write(f"- [{file}](./{file})\n")  # .md を削除した名前を使用
            f.write("\n")

# メイン処理
def main():
    wiki_path = os.path.dirname(os.path.abspath(__file__))
    keywords_file = os.path.join(wiki_path, "keywords.json")
    index_md_path = os.path.join(wiki_path, "INDEX.md")

    keywords = load_keywords(keywords_file)
    wiki_files = list_wiki_files(wiki_path)
    categorized_files, uncategorized = categorize_files(wiki_files, keywords)
    generate_index(categorized_files, uncategorized, index_md_path)

if __name__ == "__main__":
    main()
