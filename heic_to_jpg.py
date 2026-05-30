import argparse
import sys
from pathlib import Path


def convert_heic_to_jpg(input_folder: Path, output_folder: Path, quality: int, recursive: bool):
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

    output_folder.mkdir(parents=True, exist_ok=True)

    pattern = "**/*.[Hh][Ee][Ii][Cc]" if recursive else "*.[Hh][Ee][Ii][Cc]"
    heic_files = list(input_folder.glob(pattern))

    if not heic_files:
        print("Nem talalhato HEIC fajl a mappaban.")
        return

    print(f"Talalva {len(heic_files)} HEIC fajl. Konvertales ({quality}% minoseg)...")

    success, failed = 0, 0
    for heic_path in heic_files:
        output_path = output_folder / (heic_path.stem + ".jpg")
        try:
            with Image.open(heic_path) as img:
                img.convert("RGB").save(output_path, "JPEG", quality=quality)
            print(f"  OK    {heic_path.name} -> {output_path.name}")
            success += 1
        except Exception as e:
            print(f"  HIBA  {heic_path.name}: {e}")
            failed += 1

    print(f"\nKesz: {success} sikerult, {failed} sikertelen.")
    print(f"Kimenet: {output_folder}")


def main():
    parser = argparse.ArgumentParser(
        prog="heic2jpg",
        description="HEIC kepek atalakitasa JPG formatumba.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Peldak:
  heic2jpg /home/user/Kepek
      Konvertal minden HEIC-et a Kepek mappaban -> Kepek/export/

  heic2jpg /home/user/Kepek --output /home/user/JPG
      Egyedi kimeneti mappa megadasa

  heic2jpg . --quality 85
      Aktualis mappa, 85%-os JPEG minoseg

  heic2jpg /home/user/Kepek --recursive
      Almappakat is bejarja

  heic2jpg /home/user/Kepek -q 100 -r -o /tmp/output
      Minden opcio egyutt
        """,
    )
    parser.add_argument(
        "mappa",
        type=Path,
        help="A mappa amiben a HEIC fajlok vannak",
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=None,
        metavar="MAPPA",
        help="Kimeneti mappa (alapertelmezett: <mappa>/export)",
    )
    parser.add_argument(
        "-q", "--quality",
        type=int,
        default=95,
        metavar="1-100",
        help="JPEG minoseg 1-100 kozott (alapertelmezett: 95)",
    )
    parser.add_argument(
        "-r", "--recursive",
        action="store_true",
        help="Almappakat is keressen at",
    )

    args = parser.parse_args()

    if not (1 <= args.quality <= 100):
        parser.error("A --quality ertek 1 es 100 kozott kell legyen.")

    input_folder = args.mappa.resolve()
    output_folder = args.output.resolve() if args.output else input_folder / "export"

    convert_heic_to_jpg(input_folder, output_folder, args.quality, args.recursive)


if __name__ == "__main__":
    main()
