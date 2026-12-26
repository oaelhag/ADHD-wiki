from playwright.sync_api import sync_playwright
import os,glob
G='/home/claude/adhd-wiki/docs/guides/'
ids=['sleep','screens','far-parent','outbursts','mother-burnout','kid-tools','home-learning','school-partnership','emotional-illiteracy']
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(color_scheme='light')
    for i in ids:
        for src,out in [(i,i),('_s_'+i,i+'-fridge')]:
            pg.goto(f'http://localhost:8765/guides/{src}.html',wait_until='networkidle'); pg.evaluate("document.documentElement.setAttribute('data-theme','light');document.fonts.ready")
            pg.pdf(path=G+f'pdf/{out}.pdf',prefer_css_page_size=True,print_background=True)
    b.close()
for f in glob.glob(G+'_s_*'): os.remove(f)
