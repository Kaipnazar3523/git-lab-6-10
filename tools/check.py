"""Жоба файлдары мен ішкі сілтемелерін тексеру. Python 3.9+."""
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import urlsplit
from xml.etree import ElementTree


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.urls = set()
        self.ids = set()
        self.stack = []

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        self.tags.append(tag)
        if tag not in {"area", "base", "br", "col", "embed", "hr", "img",
                       "input", "link", "meta", "param", "source", "track", "wbr"}:
            self.stack.append(tag)
        if "id" in data:
            require(data["id"] not in self.ids, f"Қайталанған id: {data['id']}")
            self.ids.add(data["id"])
        if tag == "html":
            require(data.get("lang") == "kk", "lang атрибутын тексеріңіз")
        if tag == "img":
            require("alt" in data, "alt атрибуты жоқ")
        if tag in ("a", "link", "img"):
            link = data.get("src" if tag == "img" else "href")
            require(link, "Бос сілтеме")
            self.urls.add(link)

    def handle_startendtag(self, tag, attrs):
        before = len(self.stack)
        self.handle_starttag(tag, attrs)
        if len(self.stack) > before:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        require(self.stack and self.stack.pop() == tag, f"Тег реті қате: </{tag}>")


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check(root):
    heroes = {"sanzhar-favorite-hero.html", "bagdat-favorite-hero.html",
              "nurzhan-favorite-hero.html"}
    pages = {}
    for name in sorted(heroes | {"index.html"}):
        path = root / name
        require(path.is_file(), f"Файл жоқ: {name}")
        page = Page()
        text = path.read_text(encoding="utf-8")
        require(text.lower().startswith("<!doctype html>"), f"{name}: doctype жоқ")
        page.feed(text)
        page.close()
        require(not page.stack, f"{name}: жабылмаған тегтер {page.stack}")
        for tag in ["html", "title", "main", "h1"]:
            require(page.tags.count(tag) == 1, f"{name}: <{tag}> санын тексеріңіз")
        pages[name] = page
        for link in page.urls:
            url = urlsplit(link)
            if url.scheme == "https":
                continue
            target = (root / (url.path or name)).resolve()
            require(target.is_relative_to(root) and target.is_file(),
                    f"{name}: сілтеме қате — {link}")
            if target.suffix == ".svg":
                ElementTree.parse(target)
        if name != "index.html":
            require("index.html" in page.urls, f"{name}: басты бетке сілтеме жоқ")
        print(f"OK  {name}")
    require(heroes <= pages["index.html"].urls, "Кейіпкер сілтемесі жетіспейді")
    for login in ["Kaipnazar3523", "madarasancobekov-maker", "bakdat6309"]:
        require(f"https://github.com/{login}" in pages["index.html"].urls,
                f"GitHub профилін тексеріңіз: {login}")


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[1]
    check(folder.resolve())
