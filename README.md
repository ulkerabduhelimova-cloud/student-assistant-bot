# Student Assistant Bot (Deadline Xatırladıcı)

Python, SQLite və Docker ilə hazırlanmış Telegram deadline xatırladıcı botu.

## Quraşdırma (Ubuntu VM)
1. `sudo apt update && sudo apt install -y docker.io docker-compose-v2 git`
2. `git clone <REPO_LINKI> && cd student-assistant-bot`
3. `cp .env.example .env && nano .env` (BOT_TOKEN və ALLOWED_USER_IDS daxil edin)
4. `docker compose up -d --build`
5. Loqları yoxlamaq üçün: `docker compose logs -f`