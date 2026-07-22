import csv


def write_csv(file_path, headers, rows):
    """
    Write benchmark results to a CSV file.
    """

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)

    print(f"CSV saved successfully: {file_path}")