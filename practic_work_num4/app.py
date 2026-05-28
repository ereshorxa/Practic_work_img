from PIL import Image
from pathlib import Path
import time
from multiprocessing import Pool


START_FOLDER = Path("start")
PROCESSED_FOLDER = Path("processed")


def process_image(image_path):
    image = Image.open(image_path)

    image = image.rotate(-90, expand=True)

    image = image.resize((800, 600), Image.LANCZOS)

    image = image.convert("L")

    output_path = PROCESSED_FOLDER / f"out_{image_path.name}"
    image.save(output_path)

    return output_path


def process_sequential(images):
    for image_path in images:
        process_image(image_path)


def process_parallel(images):
    with Pool() as pool:
        pool.map(process_image, images)


if __name__ == "__main__":
    PROCESSED_FOLDER.mkdir(exist_ok=True)

    images = list(START_FOLDER.glob("*.jpg"))

    if not images:
        print("В папке start нет jpg-файлов")
    else:
        start_time = time.perf_counter()
        process_sequential(images)
        end_time = time.perf_counter()

        print(f"Последовательная обработка: {end_time - start_time:.4f} сек.")

        start_time = time.perf_counter()
        process_parallel(images)
        end_time = time.perf_counter()

        print(f"Параллельная обработка: {end_time - start_time:.4f} сек.")