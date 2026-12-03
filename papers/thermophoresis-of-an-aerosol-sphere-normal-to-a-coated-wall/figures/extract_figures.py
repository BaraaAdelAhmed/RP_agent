"""Cut Figs. 2-20 out of the co-author manuscript as vector PDFs (no curve is recomputed)."""
import re, pymupdf
src = pymupdf.open("../inputs/coauthor_manuscript.pdf")
out = {}
for pno, page in enumerate(src):
    blocks = page.get_text("blocks")
    caps = [b for b in blocks if re.match(r"Figure \d+:", b[4])]
    gfx = [d["rect"] for d in page.get_drawings()] + [page.get_image_bbox(i) for i in page.get_images(full=True)]
    gfx = [r for r in gfx if r.width > 0 or r.height > 0]
    prev_bottom = 50.0
    for cap in sorted(caps, key=lambda b: b[1]):
        n = int(re.match(r"Figure (\d+):", cap[4]).group(1))
        top = cap[1]
        # wide prose blocks above the caption mark where the figure starts
        prose = [b for b in blocks if ((b[2] - b[0]) > 380 or re.match(r"\d\.\d\s+[A-Z]", b[4]))
                 and b[3] < top - 2 and b[1] >= prev_bottom - 1 and not re.match(r"Figure \d+:", b[4])]
        start = max([b[3] for b in prose], default=prev_bottom)
        items = [r for r in gfx if r.y0 >= start - 1 and r.y1 <= top + 1]
        items += [pymupdf.Rect(b[:4]) for b in blocks if b[1] >= start - 1 and b[3] <= top - 1 and (b[2]-b[0]) < 380
                  and not re.match(r"\d\.\d\s+[A-Z]", b[4])]
        R = pymupdf.Rect(items[0])
        for r in items[1:]: R |= r
        R = pymupdf.Rect(60, R.y0 - 3, 552, top - 4)   # full text width, down to the caption
        out[n] = (pno, R)
        prev_bottom = cap[3]
for n, (pno, R) in sorted(out.items()):
    if n == 1: continue          # schematic is redrawn (schematic.py)
    d = pymupdf.open(); p = d.new_page(width=R.width, height=R.height)
    p.show_pdf_page(p.rect, src, pno, clip=R)
    d.save(f"fig{n:02d}.pdf", garbage=4, deflate=True)
    print(n, pno + 1, [round(v) for v in R])
