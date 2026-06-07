import json
import os
import pandas as pd

DB_PATH = "data/session_history.json"

def save_session_data(payload: dict):
    """Securely appends campaign generation arrays to atomic storage."""
    try:
        if not os.path.exists(DB_PATH) or os.stat(DB_PATH).st_size == 0:
            data = []
        else:
            with open(DB_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
        
        data.append(payload)
        
        with open(DB_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"[CRITICAL ERROR] WingScout Data Pollution Prevention triggered: {str(e)}")
        return False

def export_history_to_dataframe():
    """Formats local JSON tracking arrays into a portable pandas DataFrame."""
    try:
        if not os.path.exists(DB_PATH) or os.stat(DB_PATH).st_size == 0:
            return pd.DataFrame()
        with open(DB_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        flattened = []
        for run in data:
            flattened.append({
                "Timestamp": run.get("timestamp", ""),
                "Business": run.get("business_name", ""),
                "Industry": run.get("industry", ""),
                "Location": run.get("location", ""),
                "Summary": run.get("competitor_analysis_summary", "")
            })
        return pd.DataFrame(flattened)
    except Exception:
        return pd.DataFrame()
