from fastapi import FastAPI
from datetime import datetime, timedelta
from app.database import cve_collection

app = FastAPI()

@app.get("/{cve_id}")
def get_by_id(cve_id: str):
    res= cve_collection.find_one(
        {"cve.id" : cve_id},
        {"_id": 0}
    )

    if not res:
        return {"error" : "CVE not found"}
    return res

@app.get("/lastmod/{days}")
def get_recent_cves(days: int):
    from_date = datetime.utcnow() - timedelta(days=days)

    cves = cve_collection.find(
        {
            "cve.lastModified": {
                "$gte": from_date.isoformat()
            }
        },
        {"_id": 0}
    )

    return list(cves)