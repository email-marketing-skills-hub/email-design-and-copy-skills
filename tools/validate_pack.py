"""Validate this pack locally, without network, a connector, or any campaign action."""
from html.parser import HTMLParser
from pathlib import Path
from struct import unpack
from urllib.parse import urlsplit
import json
import re

ROOT = Path(__file__).resolve().parents[1]
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"

class EmailHTML(HTMLParser):
    void = {"meta", "img", "br", "hr"}
    forbidden = {"script", "form", "input", "iframe", "object", "embed", "video", "link"}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.urls = [], []
        self.tags = set()
    def handle_starttag(self, name, attrs):
        self.tags.add(name)
        assert name not in self.forbidden, name
        a = dict(attrs)
        assert len(a) == len(attrs), ("duplicate attribute", name, attrs)
        assert not any(x.startswith("on") for x in a), ("inline handler", name)
        if name == "img":
            assert "alt" in a
        if name == "table":
            assert a.get("role") == "presentation"
        for key in ("href", "src"):
            if key in a:
                u = urlsplit(a[key])
                assert u.scheme == "https" and u.hostname and not u.username, a[key]
                assert u.hostname.endswith((".example", ".invalid")), u.hostname
                self.urls.append(a[key])
        if name not in self.void:
            self.stack.append(name)
    def handle_endtag(self, name):
        assert self.stack and self.stack.pop() == name, ("unbalanced HTML", name)

def main():
    manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    assert re.fullmatch(SLUG, manifest["name"])
    assert 80 <= len(manifest["description"]) <= 500
    assert not any(k in manifest for k in ("hooks", "mcpServers", "userConfig", "monitors", "dependencies"))
    png = (ROOT / manifest["icon"]).read_bytes()
    assert png[:8] == b"\x89PNG\r\n\x1a\n"
    assert unpack(">II", png[16:24]) == (512, 512) and png[25] == 6, "512px RGBA required"
    folders = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    assert len(folders) == 7
    for folder in folders:
        s = (folder / "SKILL.md").read_text()
        _, front, body = s.split("---\n", 2)
        assert re.fullmatch(SLUG, folder.name) and len(folder.name) <= 64
        assert re.search(r"^name: " + folder.name + "$", front, re.M)
        desc = re.search(r"^description: (.+)$", front, re.M)
        assert desc and 1 <= len(desc[1]) <= 1024
        assert body.strip() and "TODO" not in body
        for link in re.findall(r"\]\(([^)\s]+)\)", body):
            if not urlsplit(link).scheme:
                assert (folder / urlsplit(link).path).is_file(), (folder.name, link)
        assert not any(p.is_file() for p in folder.rglob("*.py"))
    for f in (ROOT / "skills/design-email/assets/email-shell.html", ROOT / "examples/weekend-launch.html"):
        text = f.read_text()
        p = EmailHTML()
        p.feed(text)
        p.close()
        assert not p.stack and {"html", "head", "body", "table", "a", "h1"} <= p.tags and len(p.urls) == 1, f
    example = (ROOT / "examples/weekend-launch.txt").read_text()
    assert "Subject: " in example and "Preheader: " in example and "https://dockdawn.example/products/weekend-tote" in example
    assert "Fictional preview only" in example
    print("PASS: 7 skill entrypoints, local references, plugin manifest, RGBA icon and 2 safe static HTML fixtures")

if __name__ == "__main__":
    main()
