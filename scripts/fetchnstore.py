from app.services.fetcher import fetch_cve_data
from app.database import cve_collection

def run():

    cve = fetch_cve_data()

    if cve:
        cve_collection.insert_many(cve)
        print(f"cves fetched and stored successfully")

if __name__ == "__main__":
    run()
