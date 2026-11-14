import csv
import json
from pathlib import Path

INPUT_CSV = Path("data/odp_sample.csv")
OUTPUT_GEOJSON = Path("data/odp_sample.geojson")


def convert_csv_to_geojson(csv_path: Path, geojson_path: Path) -> None:
    features = []

    with csv_path.open(mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            feature = {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [
                        float(row["longitude"]),
                        float(row["latitude"]),
                    ],
                },
                "properties": {
                    "kode_perangkat": row["kode_perangkat"],
                    "tipe": row["tipe"],
                    "wilayah": row["wilayah"],
                    "sumber_data": row["sumber_data"],
                    "total_core": int(row["total_core"]),
                    "sisa_core": int(row["sisa_core"]),
                    "keterangan_lokasi": row["keterangan_lokasi"],
                },
            }
            features.append(feature)

    geojson_data = {
        "type": "FeatureCollection",
        "features": features,
    }

    with geojson_path.open(mode="w", encoding="utf-8") as f:
        json.dump(geojson_data, f, indent=2)

    print(f"Berhasil mengonversi {len(features)} titik ke {geojson_path}")


if __name__ == "__main__":
    convert_csv_to_geojson(INPUT_CSV, OUTPUT_GEOJSON)
