from pathlib import Path
import json
import qrcode

BASE_URL = "https://YOUR-DOMAIN-HERE/viewer.html?id="

base_dir = Path(__file__).resolve().parent
employees = json.loads((base_dir / "employees.json").read_text(encoding="utf-8"))

out_dir = base_dir / "generated_qrs_after_setting_domain"
out_dir.mkdir(exist_ok=True)

for item in employees:
    emp_id = str(item.get("ID", "")).strip()
    name = str(item.get("Name", "")).strip().replace(" ", "_")
    if not emp_id:
        continue

    url = f"{BASE_URL}{emp_id}"
    img = qrcode.make(url)
    img.save(out_dir / f"{emp_id}_{name}.png")

print("Done. QR codes saved in:", out_dir)
