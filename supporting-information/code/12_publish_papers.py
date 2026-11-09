"""Compile both reviewed manuscripts and export descriptively named reader PDFs."""
from pathlib import Path
import shutil
import subprocess

BASE=Path(__file__).resolve().parents[1]
PAPERS={
    'tokenized_economy':'Erhan_Senlik_AI_Tokenization_and_Welfare_EN.pdf',
    'tokenized_economy_tr':'Erhan_Senlik_Yapay_Zeka_Tokenizasyon_ve_Refah_TR.pdf',
}

def main():
    for folder in PAPERS:
        work=BASE/'manuscript'/folder
        subprocess.run(['latexmk','-pdf','-interaction=nonstopmode','-halt-on-error','main.tex'],cwd=work,check=True)
        log=(work/'main.log').read_text()
        if any(marker in log for marker in ['undefined references','undefined citations','Missing character','Overfull']):
            raise RuntimeError(f'Unresolved manuscript warning: {folder}')
        if not (work/'main.pdf').read_bytes().startswith(b'%PDF-'):
            raise RuntimeError(f'Invalid PDF: {folder}')
    out=BASE.parent/'papers';out.mkdir(exist_ok=True)
    for folder,name in PAPERS.items():
        shutil.copyfile(BASE/'manuscript'/folder/'main.pdf',out/name)
        print(f'Prepared {out/name}',flush=True)

if __name__=='__main__':main()
