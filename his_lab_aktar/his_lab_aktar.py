#!/usr/bin/env python3
"""HBYS/LIS veritabanından o günün CBC (hemogram) ve biyokimya sonuçlarını
Google Sheets'e yazar. Tekrar tekrar çalıştırılabilir (aynı protokol iki kez eklenmez).

Kullanım:
    python his_lab_aktar.py              # bugün
    python his_lab_aktar.py 2026-12-18   # belirli bir gün
Zamanlama: Windows Görev Zamanlayıcı / cron ile ör. her 15 dk'da bir.
"""
import os
import sys
from datetime import date, datetime, timedelta

import gspread
from sqlalchemy import create_engine, text

# ----------------------------------------------------------------------------
# 1) AYARLAR  (şifreleri koda yazmayın; ortam değişkeni kullanın)
# ----------------------------------------------------------------------------
DB_URL = os.environ["HBYS_DB_URL"]
# Örnekler:
#   Oracle   : oracle+oracledb://kullanici:sifre@sunucu:1521/?service_name=HBYS
#   MSSQL    : mssql+pyodbc://kullanici:sifre@sunucu/HBYS?driver=ODBC+Driver+18+for+SQL+Server
#   Postgres : postgresql+psycopg2://kullanici:sifre@sunucu:5432/hbys

SERVICE_ACCOUNT_JSON = os.environ.get("GSHEETS_SA_JSON", "service_account.json")
SPREADSHEET_ID = os.environ["GSHEETS_SPREADSHEET_ID"]  # URL'deki /d/<BU KISIM>/edit

# Listede çıkacak sütunlar: (listedeki başlık, HBYS'deki test kodu)
# Test kodlarını kendi sisteminize göre düzenleyin.
TESTLER = [
    # CBC
    ("WBC", "WBC"), ("RBC", "RBC"), ("HGB", "HGB"), ("HCT", "HCT"),
    ("MCV", "MCV"), ("MCH", "MCH"), ("MCHC", "MCHC"), ("PLT", "PLT"),
    ("NEU#", "NEU#"), ("LYM#", "LYM#"),
    # Biyokimya
    ("Glukoz", "GLU"), ("Üre", "URE"), ("Kreatinin", "CREA"),
    ("ALT", "ALT"), ("AST", "AST"), ("Na", "NA"), ("K", "K"),
    ("CRP", "CRP"),
]

# Hasta adını Sheets'e yazmak istemiyorsanız False bırakın (KVKK için önerilir).
HASTA_ADI_YAZ = False

# ----------------------------------------------------------------------------
# 2) SORGU  -- tablo/sütun adlarını kendi HBYS şemanıza göre DEĞİŞTİRİN
#    Beklenen çıktı sütunları: protokol_no, hasta_adi, test_kodu, sonuc, onay_zamani
#    Parametreler: :bas (gün başı, dahil)  :bit (ertesi gün başı, hariç)
# ----------------------------------------------------------------------------
SQL = """
SELECT  s.protokol_no,
        h.ad_soyad        AS hasta_adi,
        s.test_kodu,
        s.sonuc,
        s.onay_zamani
FROM    lab_sonuc s
JOIN    hasta h ON h.hasta_id = s.hasta_id
WHERE   s.onay_zamani >= :bas
  AND   s.onay_zamani <  :bit
  AND   s.test_kodu IN :kodlar
"""
# Not: "IN :kodlar" bazı sürücülerde çalışmaz; aşağıda sorgu her çalıştırmada
# SQLAlchemy'nin expanding parametresiyle bağlanır.


# ----------------------------------------------------------------------------
# 3) KOD
# ----------------------------------------------------------------------------
def sayiya_cevir(v):
    """'12,5' -> 12.5 ; '<0.1' gibi değerler metin olarak kalır."""
    if v is None:
        return ""
    if isinstance(v, (int, float)):
        return v
    s = str(v).strip()
    try:
        return float(s.replace(",", "."))
    except ValueError:
        return s


def pivotla(satirlar, testler=TESTLER, hasta_adi_yaz=HASTA_ADI_YAZ):
    """Uzun format (protokol, test, sonuç) -> protokol başına tek satır."""
    kod_to_baslik = {kod: baslik for baslik, kod in testler}
    hastalar = {}
    for protokol, ad, kod, sonuc, zaman in satirlar:
        kayit = hastalar.setdefault(str(protokol), {"ad": ad, "zaman": zaman, "v": {}})
        kayit["v"][kod_to_baslik[kod]] = sayiya_cevir(sonuc)
        if zaman and (kayit["zaman"] is None or zaman > kayit["zaman"]):
            kayit["zaman"] = zaman  # en son onay zamanı

    baslik = ["Protokol No"] + (["Hasta Adı"] if hasta_adi_yaz else []) \
        + ["Onay Saati"] + [b for b, _ in testler]
    sirali = sorted(hastalar.items(), key=lambda kv: (kv[1]["zaman"] is None, kv[1]["zaman"]))
    satirlar_out = []
    for protokol, k in sirali:
        zaman = k["zaman"].strftime("%H:%M") if hasattr(k["zaman"], "strftime") else ""
        satir = [protokol] + ([k["ad"]] if hasta_adi_yaz else []) + [zaman]
        satir += [k["v"].get(b, "") for b, _ in testler]
        satirlar_out.append(satir)
    return baslik, satirlar_out


def verileri_cek(engine, gun):
    bas = datetime.combine(gun, datetime.min.time())
    bit = bas + timedelta(days=1)
    kodlar = [kod for _, kod in TESTLER]
    sorgu = text(SQL).bindparams(__import__("sqlalchemy").bindparam("kodlar", expanding=True))
    with engine.connect() as con:
        return [tuple(r) for r in con.execute(sorgu, {"bas": bas, "bit": bit, "kodlar": kodlar})]


def sayfayi_hazirla(sh, gun, baslik):
    ad = gun.isoformat()
    try:
        ws = sh.worksheet(ad)
    except gspread.WorksheetNotFound:
        ws = sh.add_worksheet(title=ad, rows=500, cols=len(baslik))
        ws.append_row(baslik, value_input_option="RAW")
        ws.freeze(rows=1)
    return ws


def main():
    gun = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
    engine = create_engine(DB_URL)
    ham = verileri_cek(engine, gun)
    baslik, satirlar = pivotla(ham)

    sh = gspread.service_account(filename=SERVICE_ACCOUNT_JSON).open_by_key(SPREADSHEET_ID)
    ws = sayfayi_hazirla(sh, gun, baslik)

    mevcut = set(ws.col_values(1)[1:])           # daha önce yazılmış protokol no'lar
    yeni = [s for s in satirlar if s[0] not in mevcut]
    if yeni:
        ws.append_rows(yeni, value_input_option="RAW")
    print(f"{gun}: {len(satirlar)} protokol bulundu, {len(yeni)} yeni satır eklendi.")


if __name__ == "__main__":
    main()
