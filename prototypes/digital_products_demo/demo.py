#!/usr/bin/env python3
# Mock JP Localization Demo (75% auto)

JP_TRANSLATIONS = {
    'Welcome': 'ようこそ',
    'Dashboard': 'ダッシュボード',
    'Settings': '設定',
    'Export': 'エクスポート',
    'Tax Rate': '消費税率 (10%)',
}

def localize(text, product='Generic'):
    # Mock LLM translate + JP formats
    if text in JP_TRANSLATIONS:
        return JP_TRANSLATIONS[text]
    return text + ' [JP Localized]'

# Demo: Linear.app PM strings
strings = ['Welcome to Linear', 'View Dashboard', 'Tax Invoice']
localized = [localize(s) for s in strings]
print('Demo Output:')
for orig, loc in zip(strings, localized):
    print(f'{orig} → {loc}')

# JP Format Adapt: Date ¥
import datetime
today_jp = datetime.date.today().strftime('%Y年%m月%d日')
print(f'JP Date: {today_jp}')
print('¥10,000 (税込)')
