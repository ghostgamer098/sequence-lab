from playwright.sync_api import sync_playwright
from pathlib import Path
import re

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width":375,"height":800})
    page.goto(Path(__file__).with_name("index.html").as_uri())
    for mode in range(3):
        page.select_option("select",index=mode)
        for k in range(1,51):
            page.eval_on_selector('input','(el,k)=>{el.value=k;el.dispatchEvent(new Event("input"))}',k)
            n = int(page.inner_text("h2").split()[-1])
            a,b = (2,2) if mode == 0 else (1,0)
            assert (n-1+b)*k <= 100*a < (n+b)*k
            assert page.locator("circle").count()==13
    assert page.evaluate('document.body.scrollWidth<=innerWidth')
    browser.close()
