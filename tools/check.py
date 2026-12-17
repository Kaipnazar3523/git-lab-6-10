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



HEROES = {"sanzhar-favorite-hero.html", "bagdat-favorite-hero.html",
          "nurzhan-favorite-hero.html"}
ASSETS = {"style.css", "filter.js", "assets/batman.svg",
          "assets/spider-man.svg", "assets/iron-man.svg"}
SITE = {"index.html"} | HEROES | ASSETS


def parse_pages(root, files):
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

    return pages


def check(root, built=False):
    if built:
        contents = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
        require(contents == SITE, f"Сайт файлдарын тексеріңіз: {contents ^ SITE}")
        gallery = root
    else:
        gallery = root / "lab-7"
        for i in range(6, 11):
            require((root / f"lab-{i}/README.md").is_file(), f"№{i} сипаттамасы жоқ")
        for folder, flow in [("lab-8", "html-check.yml"), ("lab-9", "ci-cd.yml")]:
            actual = root / ".github" / "workflows" / flow
            require(actual.read_bytes() == (root / folder / flow).read_bytes(),
                    f"{flow} көшірмесін жаңартыңыз")
        require((root / "CHANGELOG.md").read_bytes() ==
                (root / "lab-10/CHANGELOG.md").read_bytes(), "CHANGELOG.md көшірмесін жаңартыңыз")
        for i in (8, 9, 10):
            require(not list((root / f"lab-{i}").glob("*.html")),
                    f"№{i} жұмысын Markdown түрінде сақтаңыз")

    for name in SITE:
        require((gallery / name).is_file(), f"Файл жоқ: {name}")
    files = sorted(gallery.glob("*.html"))
    require({p.name for p in files} == HEROES | {"index.html"}, "Галерея беттерін тексеріңіз")
    if not built:
        files += [root / "index.html", *sorted((root / "lab-6").glob("*.html")),
                  *sorted((root / "team").glob("*.html"))]
    pages = parse_pages(root, files)
    prefix = "" if built else "lab-7/"
    for name in HEROES | {"index.html"}:
        links = pages[prefix + name].urls
        require(links <= SITE, f"{name}: галереядан тыс сілтеме — {links - SITE}")
        require("index.html" in links, f"{name}: басты бетке сілтеме жоқ")
    require(HEROES | ASSETS <= pages[prefix + "index.html"].urls,
            "Мұқаба, сурет немесе сүзгі файлы жетіспейді")
    if not built:
        top = (root / "index.html").read_text(encoding="utf-8")
        source = (gallery / "index.html").read_text(encoding="utf-8")
        require(top.replace('href="lab-7/', 'href="').replace('src="lab-7/', 'src="') == source,
                "Негізгі index.html және lab-7/index.html беттерін сәйкестендіріңіз")
        allowed = {"index.html"} | {"lab-7/" + name for name in SITE}
        require(pages["index.html"].urls <= allowed, "Басты беттен тыс сілтеме бар")
        lab6 = {"nurzhan-favorite-hero.html", "sanzhar-favorite-hero.html",
                "spider-man-favorite-hero.html"}
        require(lab6 <= pages["lab-6/index.html"].urls, "№6 сілтемелерін тексеріңіз")
    print(f"{len(pages)} HTML бет тексерілді.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        check(Path(sys.argv[1]).resolve(), built=True)
    else:
        check(Path(__file__).resolve().parents[1])
