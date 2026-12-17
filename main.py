"""CLI Python penghitung denyut jantung maksimum dan zona latihan dari umur."""
import argparse
def zona_jantung(umur):
    maks=220-umur
    return maks,round(maks*0.5),round(maks*0.85)
def main():
    p=argparse.ArgumentParser(description="Zona denyut jantung"); p.add_argument("umur",type=int); a=p.parse_args()
    maks,bawah,atas=zona_jantung(a.umur); print(f"Denyut maksimum: {maks} bpm\nZona latihan: {bawah}-{atas} bpm")
if __name__=="__main__": main()
