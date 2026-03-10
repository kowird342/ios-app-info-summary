import sys
import json
import requests

def search_app(query):
    try:
        response = requests.get(f"https://itunes.apple.com/search?term={query}&entity=software&limit=5")
        response.raise_for_status()
        data = response.json()
            
        if data.get('resultCount', 0) == 0:
            print(json.dumps({"error": "No results found."}))
            return

        print(json.dumps(data.get('results', []), indent=2))
        
    except requests.exceptions.RequestException as e:
        print(json.dumps({"error": f"API Request failed: {e}"}))
    except Exception as e:
        print(json.dumps({"error": f"An unexpected error occurred: {e}"}))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "Please provide an app name as an argument."}))
        sys.exit(1)
        
    query = " ".join(sys.argv[1:])
    search_app(query)
