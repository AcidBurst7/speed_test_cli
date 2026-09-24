import argparse
import time

import requests

REQUEST_COUNT = 10
TIMEOUT = 10

def measure_speed(url: str, count: int = REQUEST_COUNT) -> None:
    times = []
    speeds = []
    total_bytes = 0

    for i in range(count):
        try:
            start = time.perf_counter()
            
            response = requests.get(url, timeout=TIMEOUT)
            response.raise_for_status()

            elapsed = time.perf_counter() - start

            downloaded_bytes = len(response.content)
            speed_mb_s = downloaded_bytes / (1024 * 1024) / elapsed

            times.append(elapsed)
            speeds.append(speed_mb_s)
            total_bytes += downloaded_bytes

            print(
                f"Запрос {i + 1}: "
                f"{elapsed:.3f} сек, "
                f"{downloaded_bytes / 1024 / 1024:.2f} МБ, "
                f"{speed_mb_s:.2f} МБ/с"
            )
        except requests.exceptions.Timeout:
            print(f"Запрос {i + 1}: превышен таймаут")

        except requests.exceptions.RequestException as error:
            print(f"Запрос {i + 1}: ошибка: {error}")

    if not times:
        print("Не удалось выполнить ни одного запроса")
        return

    average_time = sum(times) / len(times)
    average_speed = sum(speeds) / len(speeds)
    total_mb = total_bytes / (1024 * 1024)

    print()
    print("Результат:")
    print(f"Успешных запросов: {len(times)} из {count}")
    print(f"Среднее время запроса: {average_time:.3f} сек.")
    print(f"Всего скачано: {total_mb:.2f} МБ")
    print(f"Средняя скорость: {average_speed:.2f} МБ/с")    


def main():
    parser = argparse.ArgumentParser(
        description="Измерение скорости скачивания"
    )

    parser.add_argument(
        "--url",
        required=True,
        help="URL файла для скачивания",
    )

    args = parser.parse_args()

    measure_speed(args.url)


if __name__ == "__main__":
    main()