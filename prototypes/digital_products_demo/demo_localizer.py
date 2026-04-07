#!/usr/bin/env python3
# Demo JP Localization Pipeline (75% automated)
# Swap MOCK with real DeepL/Gemini API

import json
from typing import Dict, Any

MOCK_DEEPL = {
    "Dashboard": "ダッシュボード",
    "Tasks": "タスク",
    "Projects": "プロジェクト",
    "Create New": "新規作成",
    "Due Date": "期限",
    "Priority": "優先度",
    "High": "高",
    "Archive": "アーカイブ"
}

MOCK_POST_EDIT = {
    "新規作成": "新しい項目を作成",  # More natural JP
    "期限": "締切日",
    "高": "緊急"
}

def localize_ui(en_ui: Dict[str, Any]) -> Dict[str, Any]:
    # Step 1: DeepL (mock)
    raw_ja = {k: MOCK_DEEPL.get(k, k + ' (JP)') for k, v in en_ui.items()}
    
    # Step 2: LLM Post-Edit (mock rules)
    ja_ui = {k: MOCK_POST_EDIT.get(v, v) for k, v in raw_ja.items()}
    
    # Step 3: SEO/UX tweaks (e.g., polite forms)
    if 'button' in en_ui.get('type', '').lower():
        ja_ui['text'] = ja_ui.get('text', '') + ' します'
    
    return ja_ui

# Sample run
if __name__ == "__main__":
    with open("samples/en_ui.json") as f:
        en = json.load(f)
    ja = localize_ui(en)
    print(json.dumps(ja, indent=2, ensure_ascii=False))
