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
    "araraquara",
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

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("jobs", [])
    except requests.exceptions.RequestException as e:
        print(f"⚠️ Erro ao buscar vagas: {e}")
        return []
    except ValueError as e:
        print(f"⚠️ Erro ao processar resposta da API: {e}")
        return []


def filter_jobs(jobs):
    filtered = []

    for job in jobs:
        text = (
            job.get("title", "") +
            job.get("company_name", "") +
            job.get("description", "")
        ).lower()

        location = job.get("candidate_required_location", "").lower()

        matches_keyword = any(keyword in text for keyword in KEYWORDS)
        matches_location = any(loc in location for loc in LOCATION_KEYWORDS)

        if matches_keyword and matches_location:
            filtered.append(job)

    return filtered