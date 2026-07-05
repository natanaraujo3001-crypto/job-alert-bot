from apscheduler.schedulers.blocking import BlockingScheduler
from app.main import run_bot
from app.database import init_db

init_db()

scheduler = BlockingScheduler()

print("🚀 Bot rodando com memória (anti-duplicação)")

run_bot()

scheduler.add_job(run_bot, "interval", minutes=5)

try:
    scheduler.start()
except (KeyboardInterrupt, SystemExit):
    print("🛑 Bot encerrado.")