# HEIC → JPG Konverter

Python script HEIC képek automatikus JPG formátumba alakításához.

## Követelmények

- Python 3.8+
- pip

## Telepítés

```bash
pip install -r requirements.txt
```

## Használat

```bash
python heic_to_jpg.py <mappa_elérési_útja>
```

### Példák

Adott mappa megadásával:
```bash
python heic_to_jpg.py /ut/a/kepekhez
```

Az aktuális mappán futtatva:
```bash
python heic_to_jpg.py .
```

## Működés

1. Megkeresi az összes `.heic` / `.HEIC` fájlt a megadott mappában
2. Létrehoz egy `export/` almappát (ha még nem létezik)
3. Minden HEIC képet 95%-os minőségű JPG-be konvertál
4. Az eredeti fájlok **érintetlenek maradnak**

### Példa kimenet

```
Találva 3 HEIC fájl. Konvertálás...
  OK  IMG_0001.HEIC -> IMG_0001.jpg
  OK  IMG_0002.HEIC -> IMG_0002.jpg
  OK  IMG_0003.HEIC -> IMG_0003.jpg

Kész: 3 sikerült, 0 sikertelen.
Kimenet: /ut/a/kepekhez/export
```

## Fájlok

| Fájl | Leírás |
|------|--------|
| `heic_to_jpg.py` | A fő konverter script |
| `requirements.txt` | Python függőségek |
| `README.md` | Ez a dokumentáció |
