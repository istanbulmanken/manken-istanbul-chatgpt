import csv
import io
import gzip
import urllib.request

SOURCE_URL = "https://www.istanbulmanken.com.tr/output/6519862253"
OUTPUT_FILE = "products.csv.gz"

request = urllib.request.Request(
    SOURCE_URL,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(request, timeout=180) as response:
    content = response.read().decode("utf-8-sig")

reader = csv.DictReader(io.StringIO(content))
fields = list(reader.fieldnames or [])

if not {"item_id", "title", "price", "url"}.issubset(fields):
    raise ValueError("Gecersiz urun dosyasi")

for field in ["target_countries", "store_country"]:
    if field not in fields:
        fields.append(field)

rows = list(reader)

if not rows or any(None in row for row in rows):
    raise ValueError("Urun verisi eksik veya hatali")

with gzip.open(OUTPUT_FILE, "wt", encoding="utf-8", newline="") as output:
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()

    for row in rows:
        row["target_countries"] = "TR"
        row["store_country"] = "TR"
        writer.writerow(row)

print(f"{len(rows)} urun basariyla donusturuldu.")
