# Student Assistant Bot (Deadline Xatırladıcı)

Python, SQLite və Docker ilə hazırlanmış Telegram deadline xatırladıcı botu.

## Quraşdırma (Ubuntu VM)
1. `sudo apt update && sudo apt install -y docker.io docker-compose-v2 git`
2. `git clone <REPO_LINKI> && cd student-assistant-bot`
3. `cp .env.example .env && nano .env` (BOT_TOKEN və ALLOWED_USER_IDS daxil edin)
4. `docker compose up -d --build`
5. Loqları yoxlamaq üçün: `docker compose logs -f`




## Komanda və İş Bölgüsü

Layihədə Backend, Verilənlər Bazası, Təhlükəsizlik və DevOps işləri hər iki üzv arasında bərabər şəkildə bölünmüşdür:

* **Ülkər (`ulkerabduhelimova-cloud`):**
  * **Backend:** Telegram bot komandaları və əsas loqika (`bot.py`)
  * **Verilənlər bazası və planlayıcı:** SQLite strukturu (`storage.py`) və 24s/1s avtomatik xatırlatma (`scheduler.py`)
  * **Təhlükəsizlik və mühit (DevOps):** GitHub reposunun idarəsi, `.gitignore`, `.env.example` şablonu və asılılıqların sazlanması (`requirements.txt`)
  * **Test:** Telegram üzərindən funksional yoxlama (`/start`, `/add`, `/list`, `/del`)

* **Bikə (`abdullayevabike2007-collab`):**
  * **Backend və konfiqurasiya:** Konfiqurasiya modulu (`config.py`) və icazəli istifadəçi (`ALLOWED_USER_IDS`) yoxlama mexanizmi
  * **DevOps və konteynerləşdirmə:** `Dockerfile`, `docker-compose.yml` və `restart: unless-stopped` sazlanması
  * **Deployment:** Ubuntu VM-də Docker mühitinin qurulması, `.env` konfiqurasiyası və botun işə salınması
  * **Sənədləşmə:** `README.md` təlimatı və arxitektura diaqramı
