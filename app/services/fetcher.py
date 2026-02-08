import requests
# from app.config import NVD_API_URL, PAGE_SIZE

NVD_API_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"
PAGE_SIZE = 2000

def fetch_cve_data():
    start_index = 0
    cve = []

    while True:
        param = {
            "startIndex": start_index,
            "resultsPerPage": PAGE_SIZE
        }

        response = requests.get(NVD_API_URL, params=param)
        
        try:
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.HTTPError as e:
            print(f"HTTP Error: {e.response.status_code} - {e}")
            break
        except requests.exceptions.JSONDecodeError as e:
            print(f"JSON Decode Error: {e}")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")
            break

        vul = data.get("vulnerabilities", [])

        if not vul:
            break
        
        cve.extend(vul)
        start_index += PAGE_SIZE
        print(f"Fetched {len(vul)} records, total: {len(cve)}")
    
    print(f"Completed fetching all {len(cve)} CVE records")
    return cve


if __name__ == "__main__":
    fetch_cve_data()

      