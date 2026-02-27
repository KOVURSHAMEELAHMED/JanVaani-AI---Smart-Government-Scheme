import json
import os
from datetime import datetime, timedelta

class SchemeCache:
    def __init__(self, storage_path="janvaani_cache.json"):
        self.storage_path = storage_path
        self.data = self.load_data()
        
    def load_data(self):
        if os.path.exists(self.storage_path):
            try:
                with open(self.storage_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return {}
        return {}
        
    def save_data(self):
        with open(self.storage_path, 'w', encoding='utf-8') as f:
            # ensure_ascii=False is CRITICAL for Kannada text
            json.dump(self.data, f, ensure_ascii=False, indent=4)
            
    def get_cached_scheme(self, name):
        """Returns info only if it's fresh (less than 7 days old)"""
        key = name.strip().lower()
        if key in self.data:
            entry = self.data[key]
            # Handle potential date parsing errors
            try:
                last_update = datetime.fromisoformat(entry['last_updated'])
                if datetime.now() - last_update < timedelta(days=7):
                    return entry['info']
            except (ValueError, KeyError):
                return None
        return None
        
    def update_cache(self, name, info_text):
        """Saves new scrape results with a timestamp"""
        self.data[name.strip().lower()] = {
            "info": info_text,
            "last_updated": datetime.now().isoformat()
        }
        self.save_data()
