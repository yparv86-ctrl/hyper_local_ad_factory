import json
import os
import pandas as pd
from datetime import datetime

DB_PATH = "data/session_history.json"

def save_session_to_json(payload: dict):
    """Securely appends campaign generation arrays to atomic storage."""
    try:
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        if not os.path.exists(DB_PATH) or os.stat(DB_PATH).st_size == 0:
            data = []
        else:
            with open(DB_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
        
        # Add timestamp if not present
        if "timestamp" not in payload:
            payload["timestamp"] = datetime.now().isoformat()
            
        data.append(payload)
        
        with open(DB_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"[CRITICAL ERROR] Storage failure: {str(e)}")
        return False

def export_to_dataframe(data_list: list):
    """Formats list of campaign data into a portable pandas DataFrame."""
    try:
        flattened = []
        for run in data_list:
            # Extract basic info
            row = {
                "Timestamp": run.get("timestamp", ""),
                "Competitor Analysis": run.get("competitor_analysis_summary", ""),
                "Executive Summary": run.get("executive_summary", "")
            }
            
            # Extract metrics
            metrics = run.get("enterprise_metrics", {})
            if isinstance(metrics, dict):
                row.update({
                    "Brand Alignment": metrics.get("brand_alignment"),
                    "Conversion Prob": metrics.get("conversion_probability"),
                    "Market Fit": metrics.get("market_fit"),
                    "Innovation Score": metrics.get("innovation_score")
                })
            
            flattened.append(row)
        return pd.DataFrame(flattened)
    except Exception as e:
        print(f"Export error: {e}")
        return pd.DataFrame()

def export_history_to_dataframe():
    """Formats local JSON tracking arrays into a portable pandas DataFrame."""
    try:
        if not os.path.exists(DB_PATH) or os.stat(DB_PATH).st_size == 0:
            return pd.DataFrame()
        with open(DB_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        return export_to_dataframe(data)
    except Exception:
        return pd.DataFrame()
