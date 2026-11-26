from pathlib import Path
import time,urllib.request
from playwright.sync_api import sync_playwright
from PIL import Image
out=Path("render-output");out.mkdir(exist_ok=True)
preview=Path("docs/generated");preview.mkdir(parents=True,exist_ok=True)
url="http://127.0.0.1:8080"
for _ in range(60):
    try:urllib.request.urlopen(url,timeout=2);break
    except Exception:time.sleep(1)
else:raise RuntimeError("H5 server unavailable")
with sync_playwright() as p:
    browser=p.chromium.launch()
    page=browser.new_page(viewport={"width":390,"height":844},device_scale_factor=1,is_mobile=True,has_touch=True)
    page.goto(url,wait_until="domcontentloaded")
    page.wait_for_timeout(3500)
    assert len(page.locator("body").inner_text().strip())>5,"H5 UI did not render"
    page.screenshot(path=str(out/"home.png"),full_page=True)
    browser.close()
im=Image.open(out/"home.png");im.thumbnail((780,1200));im.save(preview/"preview.webp",quality=88)
