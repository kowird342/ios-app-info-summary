import sys
import re
import json
import requests

def fetch_app_info(query):
    # Check if the query is a URL
    url_match = re.search(r'id(\d+)', query)
    
    app_id = url_match.group(1) if url_match else query

    try:
        response = requests.get(f"https://itunes.apple.com/lookup?id={app_id}")
        response.raise_for_status()
        data = response.json()

        if data.get('resultCount', 0) == 0:
            print(json.dumps({"error": "No results found for given ID."}))
            return

        print(json.dumps(data.get('results', []), indent=2))
        
    except requests.exceptions.RequestException as e:
        print(json.dumps({"error": f"API Request failed: {e}"}))
    except Exception as e:
        print(json.dumps({"error": f"An unexpected error occurred: {e}"}))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Please provide an app URL or ID as an argument."}))
        sys.exit(1)
        
    query = sys.argv[1]
    fetch_app_info(query)
