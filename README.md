# Student Assistant Bot

Telegram üzərindən işləyən, tələbələrin tapşırıq və deadline-larını izləməyə kömək edən botdur. Lokal siyahı idarəetməsini (`bot.py`), planlı fon yoxlamasını (`apscheduler`) və Google Classroom API v1-dən (`classroom.py`) yalnız oxuma (`readonly`) icazəsi ilə kurs/tapşırıq məlumatlarının çəkilməsini birləşdirir.

- **Bot adı / istifadəçi adı:** `@student_assistant_bot` *(əgər fərqlidirsə, real username ilə əvəz edin)*

## Nə ilə yazılıb?
- **Dil / Mühit:** Python
- **İnteqrasiya:** Google Classroom API v1 (`courses.readonly`, `coursework.me.readonly`, OAuth2 `credentials.json` / `token.json`)
- **Fon işləri:** `apscheduler` (`check_deadlines`)
- **Yaddaş:** Lokal baza (SQLite / JSON)
- **Konteynerləşdirmə:** Docker / Docker Compose (`Dockerfile`, `docker-compose.yml`)

## Necə işə salınır?
1. Reposu klonlayın və `.env.example` əsasında lokal `.env` yaradın (`.env`, `token.json` və `credentials.json` `.gitignore` ilə qorunur; GitHub-a əlavə edilmir).
2. Təhlükəsizlik üçün əvvəlki testlərdə görünmüş Telegram bot tokenini və Google `client_secret`-i yeniləyin, sonra yeni `token.json` yaradın.
3. **Lokal işə salma:** asılılıqları quraşdırıb `bot.py`-ni başladın.
4. **Docker ilə işə salma:** `docker compose up -d --build` (və ya `Dockerfile` ilə yığım) vasitəsilə konteyneri işə salın.

## Komanda və iş bölgüsü (50/50 — Bərabər Mürəkkəblik)
Hər iki üzv Git, mühit/Docker, kod/API, təhlükəsizlik və sənədləşmə istiqamətlərinin hamısında eyni çətinlik səviyyəsində iştirak edib:

- **Ülkər (`ulkerabduhelimova-cloud`) — 50%**
  - **Git:** Branch açma, commit/push sinxronizasiyası, `.gitignore` və `.env.example` yoxlanışı.
  - **Mühit / Docker:** Konteynerin (`a50d86c0af07`) restart, log və mühit dəyişənlərinin ilkin yoxlanışı.
  - **Kod və API:** `bot.py` əmrlərinin (`/start`, `/add`, `/list`, `/del`) sınağı və `classroom.py` çağırış axınının nəzərdən keçirilməsi.
  - **Təhlükəsizlik və sənədləşmə:** Token/secret yenilənməsindən sonra lokal test qeydləri, README-nin bir hissəsi və demo ssenarisi.

- **Bikə (`abdullayevabike2007-collab`) — 50%**
  - **Git:** PR/commit nəzarəti, fayl təmizliyi, versiya və konfiqurasiya uyğunluğu.
  - **Mühit / Docker:** `Dockerfile` / `docker-compose` uyğunluğunun yoxlanışı, log izləmə və açar rotasiyasından sonra mühitin təsdiqi.
  - **Kod və API:** `classroom.py` və OAuth2 `readonly` scope məntiqinin yoxlanışı, həmçinin `bot.py` / `apscheduler` axını ilə tanışlıq.
  - **Təhlükəsizlik və sənədləşmə:** Məhdudiyyətlərin (multi-user, auto-sync) qeydi, arxitektur diaqram/təqdimat düzəlişləri və sual-cavab hazırlığı.

## Məhdudiyyətlər və növbəti addımlar
- `/classroom` komandası vasitəsilə aktiv və vaxtı bitmiş (`dueDate < now`) tapşırıqların ayrılması.
- `/list` ilə Classroom-un avtomatik sinxronizasiyası və multi-user OAuth dəstəyi.
