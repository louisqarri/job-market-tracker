import json
from datetime import date, timedelta
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def save_to_json(extracted_data, source):
    folder = PROJECT_ROOT / "data" / "raw" / source
    folder.mkdir(parents=True, exist_ok=True)

    file_path = folder / f"{source}_data_{date.today()}.json"
    with open(file_path, "w", encoding="utf-8") as json_outfile:
        json.dump(extracted_data, json_outfile, indent=4, ensure_ascii=False)

def delete_old_json(source):
    today = date.today()
    cutoff = today - timedelta(days=7)
    folder = PROJECT_ROOT / "data" / "raw" / source

    for file in folder.glob("*.json"):
        date_text = Path(file).stem.split("_")[-1]
        file_date = date.fromisoformat(date_text)

        if file_date < cutoff:
            file.unlink()
