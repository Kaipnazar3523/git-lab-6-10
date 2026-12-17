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
        if tag in ("a", "link", "img", "script"):
            link = data.get("src" if tag in ("img", "script") else "href")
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
    labs = [f"lab-{i}" for i in range(6, 11)]
    required = ["index.html", "team/index.html", "team.js", "lab-7/filter.js"]
    required += [f"{folder}/index.html" for folder in labs]
    for name in required:
        require((root / name).is_file(), f"Файл жоқ: {name}")

    files = [root / "index.html"]
    for folder in [*labs, "team"]:
        files.extend(sorted((root / folder).rglob("*.html")))
    pages = {}
    for path in files:
        name = path.relative_to(root).as_posix()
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
            if url.scheme == "https" and url.netloc:
                continue
            target = (path.parent / url.path).resolve() if url.path else path
            require(target.is_relative_to(root) and target.is_file(),
                    f"{name}: сілтеме қате — {link}")
            if target.suffix == ".svg":
                ElementTree.parse(target)
            if url.fragment and not url.path:
                require(url.fragment in page.ids, f"{name}: #{url.fragment} жоқ")
        print(f"OK  {name}")

    for folder in labs:
        link = f"{folder}/index.html"
        require(link in pages["index.html"].urls, f"Басты бетте {link} жоқ")
    for folder in ["lab-6", "lab-7"]:
        for key in ["nurzhan", "sanzhar", "bagdat"]:
            if folder == "lab-6" and key == "bagdat":
                key = "spider-man"
            hero = f"{key}-favorite-hero.html"
            require(hero in pages[folder + "/index.html"].urls, f"Сілтеме жоқ: {hero}")
            if folder == "lab-7":
                require("index.html" in pages[folder + "/" + hero].urls, hero)
    for login in ["Kaipnazar3523", "madarasancobekov-maker", "bakdat6309"]:
        require(f"https://github.com/{login}" in pages["index.html"].urls, login)
    for folder, flow in [("lab-8", "html-check.yml"), ("lab-9", "ci-cd.yml")]:
        actual = root / ".github" / "workflows" / flow
        if actual.exists():
            require(actual.read_bytes() == (root / folder / flow).read_bytes(),
                    f"{flow} көшірмесін жаңартыңыз")
    print(f"{len(pages)} HTML бет тексерілді.")


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[1]
    check(folder.resolve())
