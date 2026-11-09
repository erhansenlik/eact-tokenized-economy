"""Rebuild the offline research package; stop immediately on a failed step."""
from pathlib import Path
import argparse
import os
import subprocess
import sys

BASE=Path(__file__).resolve().parent

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf',action='store_true',help='Also compile PDFs with latexmk')
    args=parser.parse_args()
    env={**os.environ,'MPLBACKEND':'Agg'}
    for name in ['07_market_economics.py','09_global_economy.py','08_manuscript_tables.py',
                 '10_explanatory_figures.py','turkish_publication.py','11_claim_valuation.py','13_information_model.py']:
        print(f'Running {name}',flush=True)
        subprocess.run([sys.executable,str(BASE/'code'/name)],cwd=BASE,env=env,check=True)
    subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],cwd=BASE,check=True)
    if args.pdf:
        subprocess.run([sys.executable,str(BASE/'code/12_publish_papers.py')],cwd=BASE,check=True)

if __name__=='__main__': main()
