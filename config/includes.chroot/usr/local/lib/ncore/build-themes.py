#!/usr/bin/env python3
"""Gera os temas Ncore-Navy, Ncore-Ocean e Ncore-Midnight a partir do Arc-Dark.
Cores neutras/escuras (cinza azulado) viram azul escuro; o azul de destaque fica igual."""
import colorsys, os, re, shutil, sys

SRC = os.environ.get("NCORE_SRC", "/usr/share/themes/Arc-Dark")
DST = os.environ.get("NCORE_DST", "/usr/share/themes")

THEMES = {
    "Ncore-Navy":     dict(hue=222, sat=0.62, light=0.80),
    "Ncore-Ocean":    dict(hue=203, sat=0.58, light=0.84),
    "Ncore-Midnight": dict(hue=228, sat=0.55, light=0.52),
}
DROP = ("cinnamon", "gnome-shell", "plank", "unity", "metacity-1", "openbox-3")
HEX = re.compile(r"#([0-9a-fA-F]{6})\b")
RGB = re.compile(r"(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)")

def recolor(r, g, b, p):
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    if s < 0.30 and 0.03 < l < 0.42:
        r2, g2, b2 = colorsys.hls_to_rgb(p["hue"] / 360, min(1, l * p["light"]), p["sat"])
        return round(r2 * 255), round(g2 * 255), round(b2 * 255)
    return None

def fix_text(txt, p):
    def hx(m):
        v = m.group(1)
        c = recolor(int(v[0:2], 16), int(v[2:4], 16), int(v[4:6], 16), p)
        return m.group(0) if c is None else "#%02x%02x%02x" % c
    def rg(m):
        c = recolor(int(m.group(2)), int(m.group(3)), int(m.group(4)), p)
        return m.group(0) if c is None else "%s(%d,%d,%d" % ((m.group(1),) + c)
    return RGB.sub(rg, HEX.sub(hx, txt))

def main():
    if not os.path.isdir(SRC):
        sys.exit("Tema base nao encontrado: %s (instale o pacote arc-theme)" % SRC)
    for name, p in THEMES.items():
        out = os.path.join(DST, name)
        shutil.rmtree(out, ignore_errors=True)
        shutil.copytree(SRC, out, symlinks=True)
        for d in DROP:
            shutil.rmtree(os.path.join(out, d), ignore_errors=True)
        for root, _, files in os.walk(out):
            for f in files:
                path = os.path.join(root, f)
                if os.path.islink(path) or not f.lower().endswith((".css", ".xpm", ".svg", ".theme")) \
                        and f not in ("gtkrc", "themerc"):
                    continue
                try:
                    with open(path, encoding="utf-8") as fh:
                        txt = fh.read()
                except (UnicodeDecodeError, OSError):
                    continue
                new = fix_text(txt, p)
                if f == "index.theme":
                    new = new.replace("Arc-Dark", name).replace("Arc", name)
                if new != txt:
                    with open(path, "w", encoding="utf-8") as fh:
                        fh.write(new)
        print("tema gerado:", name)

if __name__ == "__main__":
    main()
