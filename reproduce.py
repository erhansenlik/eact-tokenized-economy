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
    for name in ['01_rolling_flagships.py','02_energy_implied_prices.py','04_summary_tables.py',
                 '05_turkiye_training_cost.py','06_simulation.py','03_figures.py',
                 '07_market_economics.py','09_global_economy.py','08_manuscript_tables.py','10_explanatory_figures.py','turkish_publication.py','11_claim_valuation.py']:
        print(f'Running {name}',flush=True)
        subprocess.run([sys.executable,str(BASE/'code'/name)],cwd=BASE,env=env,check=True)
    subprocess.run([sys.executable,str(BASE/'manuscript/build_variants.py')],cwd=BASE,check=True)
    subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],cwd=BASE,check=True)
    if args.pdf:
        for folder in ['tokenized_economy','tokenized_economy_tr','applied_energy','tfsc','fgcs']:
            subprocess.run(['latexmk','-pdf','-interaction=nonstopmode','-halt-on-error','main.tex'],
                           cwd=BASE/'manuscript'/folder,check=True)

if __name__=='__main__': main()
