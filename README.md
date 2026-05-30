# HEIC → JPG Konverter

Python script HEIC képek automatikus JPG formátumba alakításához.  
Telepítés után a `heic2jpg` parancs globálisan elérhető a rendszeren.

## Telepítés

```bash
git clone <repo-url>
cd heic2jpg
pip install -e .
```

Ezután a `heic2jpg` parancs **bárhonnan elérhető** a terminálon.

## Használat

```
heic2jpg <mappa> [opciók]
```

### Paraméterek

| Paraméter | Rövid | Leírás | Alapértelmezett |
|-----------|-------|--------|-----------------|
| `mappa` | | A mappa ahol a HEIC fájlok vannak | _(kötelező)_ |
| `--output MAPPA` | `-o` | Kimeneti mappa | `<mappa>/export` |
| `--quality 1-100` | `-q` | JPEG minőség | `95` |
| `--recursive` | `-r` | Almappákat is dolgozza fel | kikapcsolva |
| `--help` | `-h` | Súgó megjelenítése | |

### Példák

```bash
# Alap használat - eredmény a Kepek/export/ mappába kerül
heic2jpg /home/user/Kepek

# Egyedi kimeneti mappa
heic2jpg /home/user/Kepek --output /home/user/JPG

# Aktuális mappa, kisebb fájlméret (85%-os minőség)
heic2jpg . --quality 85

# Almappákat is dolgozza fel
heic2jpg /home/user/Kepek --recursive

# Minden opció egyszerre
heic2jpg /home/user/Kepek -q 100 -r -o /tmp/output

# Súgó megjelenítése
heic2jpg --help
```

### Példa kimenet

```
Találva 3 HEIC fájl. Konvertálás (95% minőség)...
  OK    IMG_0001.HEIC -> IMG_0001.jpg
  OK    IMG_0002.HEIC -> IMG_0002.jpg
  OK    IMG_0003.HEIC -> IMG_0003.jpg

Kész: 3 sikerült, 0 sikertelen.
Kimenet: /home/user/Kepek/export
```

## Fájlok

| Fájl | Leírás |
|------|--------|
| `heic_to_jpg.py` | A fő konverter script |
| `pyproject.toml` | Csomag konfiguráció (globális telepítéshez) |
| `requirements.txt` | Python függőségek |
| `README.md` | Ez a dokumentáció |
