"""Export the current SVG master to the paper PDF with Chrome (preserves gradients)."""
from pathlib import Path
import subprocess,tempfile
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
chrome='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
svg=(ROOT/'source/method.svg').read_text()
root = ET.fromstring(svg)
width, height = (int(root.attrib[key]) for key in ("width", "height"))
with tempfile.TemporaryDirectory(prefix='cocd-svg-') as d:
    html=Path(d)/'figure.html'
    html.write_text(f'<meta charset="utf-8"><style>@page{{size:{width}px {height}px;margin:0}}html,body{{margin:0;padding:0}}svg{{display:block}}</style>' + svg)
    subprocess.run([chrome,'--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--user-data-dir='+d+'/chrome','--print-to-pdf='+str(ROOT/'figures_dlr/method.pdf'),html.as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print(ROOT/'figures_dlr/method.pdf')
