"""Cut Figs. 2-16 out of the co-author manuscript as vector PDFs (no curve is recomputed).
Each figure is the cluster of vector drawings directly above its caption, widened to the text width and
extended to the text labels (axis titles, legends, panel letters) that belong to it."""
import re, pymupdf
src = pymupdf.open("../inputs/coauthor_manuscript.pdf")
W = src[0].rect.width
for pno, page in enumerate(src):
    blocks = page.get_text("blocks")
    caps = sorted([b for b in blocks if re.match(r"Figure \d+\.", b[4])], key=lambda b: b[1])
    draws = [d["rect"] for d in page.get_drawings() if d["rect"].height < 400]
    for cap in caps:
        n = int(re.match(r"Figure (\d+)\.", cap[4]).group(1))
        if n == 1:
            continue  # schematic is drawn in TikZ in main.tex
        top = cap[1]
        cand = sorted([r for r in draws if r.y1 <= top + 1], key=lambda r: -r.y1)
        y0 = cand[0].y0; y1 = cand[0].y1
        for r in cand[1:]:
            if r.y1 >= y0 - 25:
                y0 = min(y0, r.y0)
        # prose lines (font >= 9.5 pt, long lines) above the drawings bound the figure from above
        prose_bottom = 40.0
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                bb = pymupdf.Rect(l["bbox"]); size = max(s["size"] for s in l["spans"])
                if bb.y1 <= y0 + 2 and (bb.width > 250 or size > 10.5):
                    prose_bottom = max(prose_bottom, bb.y1)
        # labels between the prose and the drawings belong to the figure
        R = pymupdf.Rect(70, prose_bottom + 2, W - 70, top - 3)
        d = pymupdf.open(); p = d.new_page(width=R.width, height=R.height)
        p.show_pdf_page(p.rect, src, pno, clip=R)
        d.save(f"fig{n:02d}.pdf", garbage=4, deflate=True)
        print(n, pno + 1, [round(v) for v in R])
