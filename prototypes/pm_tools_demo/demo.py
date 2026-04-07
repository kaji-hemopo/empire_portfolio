import json
import sys
from datetime import datetime

def localize_task(task):
    loc = task.copy()
    # Label translations
    translations = {
        "name": "名前",
        "due": "期限",
        "cost": "金額",
        "assignee": "担当",
        "status": "状態",
        "priority": "優先度"
    }
    for en, jp in translations.items():
        if en in loc:
            loc[jp] = loc.pop(en)
    
    # JP date format
    if "due" in task:
        try:
            dt = datetime.strptime(task["due"], "%Y-%m-%d")
            loc["期限"] = dt.strftime("%Y年%m月%d日")
        except:
            pass
    
    # Currency to ¥ (assume input in numbers)
    if "cost" in task:
        cost = int(task["cost"])
        loc["金額"] = f"¥{cost:,}"
    
    return loc

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python demo.py <input.json>")
        sys.exit(1)
    
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    if isinstance(data, list):
        localized = [localize_task(task) for task in data]
    else:
        localized = localize_task(data)
    
    print(json.dumps(localized, ensure_ascii=False, indent=2))
