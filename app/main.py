from app.jobs import fetch_jobs, filter_jobs
from app.telegram_bot import send_message
from app.database import init_db, job_exists, save_job


def run_bot():
    print("🔎 Buscando vagas...")

    jobs = fetch_jobs()
    filtered = filter_jobs(jobs)

    for job in filtered[:5]:

        job_id = job["url"]  # usamos URL como ID único

        if job_exists(job_id):
            print("⏭ Já enviada:", job["title"])
            continue

        msg = f"""📢 Nova vaga!

💼 {job['title']}
🏢 {job['company_name']}
📍 {job['candidate_required_location']}

🔗 {job['url']}"""

        send_message(msg)
        save_job(job_id)

        print("📨 Enviada:", job["title"])