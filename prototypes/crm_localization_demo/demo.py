import json
from datetime import datetime

JP_TRANSLATIONS = {
    'Name': '名前',
    'Email': 'メールアドレス',
    'Amount (USD)': '金額 (¥)',
    'Date': '日付',
    'Status': 'ステータス',
    'active': 'アクティブ',
    'inactive': '非アクティブ'
}

def localize(data):
    if isinstance(data, dict):
        localized = {}
        for key, value in data.items():
            if isinstance(value, dict):
                localized[key] = localize(value)
            elif isinstance(value, list):
                localized[key] = [localize(item) if isinstance(item, dict) else item for item in value]
            elif key in JP_TRANSLATIONS:
                localized[key] = JP_TRANSLATIONS[key]
            else:
                localized[key] = value
        # Special handling for values
        if 'contacts' in localized or list(localized.keys())[0] == 'name':  # handle flat too
            if isinstance(localized.get('amount'), (int, float)):
                localized['amount'] = f"¥{localized['amount'] * 140:.0f}"
            if isinstance(localized.get('date'), str) and len(localized['date']) == 10:
                try:
                    dt = datetime.strptime(localized['date'], '%Y-%m-%d')
                    localized['date'] = dt.strftime('%Y年%m月%d日')
                except:
                    pass
        return localized
    elif isinstance(data, list):
        return [localize(item) for item in data]
    return data

if __name__ == '__main__':
    import sys
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('input', nargs='?', default='sample_crm.json')
    args = parser.parse_args()
    
    with open(args.input, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    localized = localize(data)
    
    output = args.input.replace('.json', '_localized.json')
    with open(output, 'w', encoding='utf-8') as f:
        json.dump(localized, f, ensure_ascii=False, indent=2)
    
    print(f'Localized data saved to {output}')
