from pathlib import Path
import argparse
import shutil

def parse_args():
    parser = argparse.ArgumentParser(description="Копіювання файлів з сортуванням за розширеннями.")
    parser.add_argument("--source", type=Path, required=True, help="Шлях до вихідної директорії")
    parser.add_argument("--dest", type=Path, default=Path("dist"), help="Шлях до директорії призначення")
    return parser.parse_args()

def copy_files(src, dst):
    try:
        for item in src.iterdir():
            print(item)
            if item.is_dir():
                copy_files(item, dst)
                # Рекурсивний виклик для піддиректорії
            else:
                ext = item.suffix.lstrip(".") or "no_ext"
                dest_folder = dst / ext
                dest_folder.mkdir(parents=True, exist_ok=True)
                
                
                shutil.copy(item, dest_folder / item.name)
                # Копіювання файлу
    except Exception as e:
        print(f"Помилка при копіюванні файлів: {e}")

def main():
    args = parse_args()
    print(args.source, args.dest)
    args.dest.mkdir(parents=True, exist_ok=True)  # Створюємо директорію призначення, якщо вона не існує
    copy_files(args.source, args.dest)


if __name__ == "__main__":
    main()