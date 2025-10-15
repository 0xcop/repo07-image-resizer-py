from PIL import Image
from pathlib import Path

def resize_dir(src='in', dst='out', width=512):
    src, dst = Path(src), Path(dst)
    dst.mkdir(exist_ok=True)
    for p in src.glob('*.*'):
        with Image.open(p) as img:
            wpercent = (width / float(img.size[0]))
            hsize = int((float(img.size[1]) * float(wpercent)))
            img.resize((width, hsize)).save(dst / p.name)

if __name__ == "__main__":
    resize_dir()
