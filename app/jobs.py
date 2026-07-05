import requests

KEYWORDS = [
    "linux",
    "infra",
    "infraestrutura",
    "it support",
    "support engineer",
    "sysadmin",
    "devops",
    "sre",
    "cloud",
    "aws",
    "azure"
]

LOCATION_KEYWORDS = [
    "Araraquara"
    "brazil",
    "brasil",
    "são paulo",
    "sao paulo",
    "sp",
    "remote",
    "worldwide"
]


def fetch_jobs():
    url = "https://remotive.com/api/remote-jobs"

    response = requests.get(url)
    data = response.json()

    return data["jobs"]

def filter_jobs(jobs):
    filtered = []

    for job in jobs:
        text = (
            job["title"] +
            job["company_name"] +
            job.get("description", "")
        ).lower()

        if any(keyword in text for keyword in KEYWORDS):
            filtered.append(job)

    return filtered