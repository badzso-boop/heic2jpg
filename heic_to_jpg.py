import argparse
import sys
from pathlib import Path

def convert_heic_to_jpg(input_folder: Path):
    try:
        from pillow_heif import register_heif_opener
        from PIL import Image
        register_heif_opener()
    except ImportError:
        print("Hiba: Telepitsd a szukseges csomagokat:")
        print("  pip install pillow-heif Pillow")
        sys.exit(1)

    if not input_folder.is_dir():
        print(f"Hiba: '{input_folder}' nem letezik vagy nem mappa.")
        sys.exit(1)

    export_folder = input_folder / "export"
    export_folder.mkdir(exist_ok=True)

    heic_files = list(input_folder.glob("*.[Hh][Ee][Ii][Cc]"))

    if not heic_files:
        print("Nem talalhato HEIC fajl a mappaban.")
        return

    print(f"Talalva {len(heic_files)} HEIC fajl. Konvertales...")

    success, failed = 0, 0
    for heic_path in heic_files:
        output_path = export_folder / (heic_path.stem + ".jpg")
        try:
            with Image.open(heic_path) as img:
                img.convert("RGB").save(output_path, "JPEG", quality=95)
            print(f"  OK  {heic_path.name} -> {output_path.name}")
            success += 1
        except Exception as e:
            print(f"  HIBA  {heic_path.name}: {e}")
            failed += 1

    print(f"\nKesz: {success} sikerult, {failed} sikertelen.")
    print(f"Kimenet: {export_folder}")


def main():
    parser = argparse.ArgumentParser(
        description="HEIC kepek atalakitasa JPG formatumba."
    )
    parser.add_argument("mappa", type=Path, help="A mappa amiben a HEIC fajlok vannak")
    args = parser.parse_args()
    convert_heic_to_jpg(args.mappa)


if __name__ == "__main__":
    main()
