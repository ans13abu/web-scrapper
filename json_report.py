import json

def write_json_report(page_data: dict, filename="report.json"):
    # Convert page_data.values to a sorted list (sorted by url) and write to a json file with the given filename
    sorted_pages = sorted(page_data.values(), key=lambda x: x['url'])
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(sorted_pages, f, ensure_ascii=False, indent=4)