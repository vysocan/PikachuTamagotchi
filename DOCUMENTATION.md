# Pikachu Tamagotchi - Dokumentace Projektu

## 📁 Struktura Projektu

```
pikachu-tamagotchi/
├── app/
│   ├── __init__.py              # Flask app factory
│   ├── models.py                # Database models
│   ├── game_logic.py            # Core game mechanics
│   ├── auth/
│   │   ├── __init__.py
│   │   └── routes.py            # Auth endpoints
│   ├── api/
│   │   ├── __init__.py
│   │   ├── pikachu.py           # Pikachu API
│   │   ├── achievements.py      # Achievements API
│   │   ├── minigames.py         # Minigames API
│   │   └── user.py              # User API
│   ├── main/
│   │   └── __init__.py          # Main routes
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css        # 8-bit retro styling
│   │   └── js/
│   │       └── app.js           # Frontend logic
│   └── templates/
│       └── index.html           # SPA template
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Test fixtures
│   ├── test_auth.py             # Auth tests
│   ├── test_api.py              # API tests
│   └── test_game_logic.py       # Game logic tests
├── config.py                    # Configuration
├── run.py                       # Application entry point
├── requirements.txt             # Python dependencies
├── setup.sh                     # Linux setup script
├── setup.bat                    # Windows setup script
├── .env                         # Environment variables
├── .gitignore                   # Git ignore rules
├── README.md                    # Main documentation
├── GUIDE.md                     # User guide
├── CHANGELOG.md                 # Version history
└── LICENSE                      # MIT License
```

## 🎯 Hlavní Komponenty

### Backend (Flask)

#### 1. Models (`app/models.py`)
- **User**: Uživatelský účet
  - username, password_hash
  - one-to-one relationship s Pikachu
  - one-to-many s Achievements a MinigameScores

- **Pikachu**: Virtuální mazlíček
  - 5 stavů (hunger, energy, health, mood, hygiene)
  - currency (pikacoins, score)
  - cooldowns pro akce
  - tracking pro speciální eventy

- **Achievement**: Herní úspěchy
  - achievement_name, achievement_type
  - unlocked_at timestamp

- **MinigameScore**: Výsledky mini-her
  - game_type, score
  - timestamp

#### 2. Game Logic (`app/game_logic.py`)
- **calculate_hunger()**: Logaritmická progrese hladu
  ```python
  Hlad(t) = 100 - 100 * e^(-0.002 * t)
  ```
- **update_pikachu_state()**: Automatická aktualizace stavů
- **perform_action()**: Provádění akcí s cooldowny
- **check_tmobile_moment()**: T-Mobile marketing moment
- **random_event_check()**: Automatické eventy (20% šance)
- **special_event_check()**: Speciální eventy (Meteorit, Ghost Mode)
- **check_achievements()**: Kontrola a unlock achievementů

#### 3. API Endpoints

**Authentication** (`app/auth/routes.py`)
```
POST   /api/auth/register    - Registrace
POST   /api/auth/login       - Přihlášení
POST   /api/auth/logout      - Odhlášení
GET    /api/auth/status      - Status přihlášení
```

**Pikachu** (`app/api/pikachu.py`)
```
GET    /api/pikachu/status   - Získat stav
POST   /api/pikachu/action   - Provést akci
POST   /api/pikachu/save     - Uložit stav
GET    /api/pikachu/stats    - Statistiky
POST   /api/pikachu/revive   - Oživit
```

**Ostatní**
```
GET    /api/achievements     - Seznam achievementů
GET    /api/leaderboard      - Žebříček
POST   /api/minigame/start   - Start mini-hry
POST   /api/minigame/submit  - Submit výsledku
GET    /api/user/profile     - Uživatelský profil
```

### Frontend (Vanilla JS)

#### 1. PikachuTamagotchi Class (`app/static/js/app.js`)

**Hlavní metody:**
- `init()`: Inicializace aplikace
- `checkAuthStatus()`: Kontrola přihlášení
- `login()`, `register()`, `logout()`: Autentifikace
- `loadGame()`: Načtení hry
- `startGameLoop()`: Spuštění game loop (10s)
- `updatePikachuStatus()`: Aktualizace stavu
- `performAction()`: Provedení akce
- `updateUI()`: Aktualizace UI
- `animatePikachu()`: Animace Pikachu
- `handleEvent()`, `handleSpecialEvent()`: Event handling
- `showTMobileJoke()`: Zobrazení T-Mobile vtipu
- `showAchievements()`, `showLeaderboard()`: Modální okna

#### 2. UI Komponenty (`app/templates/index.html`)

**Screens:**
- `auth-screen`: Přihlášení/registrace
- `game-screen`: Hlavní hra

**Elements:**
- Header: Jméno Pikachu, username, logout
- Pikachu sprite: Animovaný 8-bit Pikachu
- Stats bars: 5 progress barů
- Action buttons: 8 tlačítek s ikonami
- Currency display: PikáCoiny + Skóre
- Achievements/Leaderboard buttons
- Modal: Pro eventy a dialogy
- Notifications: Toast notifikace

#### 3. Styling (`app/static/css/style.css`)

**CSS Features:**
- 8-bit retro pixel art styl
- CSS custom properties (--pink-primary, atd.)
- Flexbox + Grid layout
- Responsivní design (320px - 1920px)
- Animace: bounce, shake, slideIn
- Button hover/active effects
- Progress bars s color coding

## 🎮 Game Mechanics

### Logaritmická Progrese Hladu

```python
def calculate_hunger(time_delta_minutes):
    return 100 - 100 * math.exp(-0.002 * time_delta_minutes)
```

**Praktické výsledky:**
- 1 hodina: ~12% hlad
- 4 hodiny: ~55% hlad
- 8 hodin: ~86% hlad
- 24 hodin: ~100% hlad → SMRT

### Game Loop (10 sekund)

1. Update Pikachu state (server-side)
2. Calculate hunger based on time since last fed
3. Degrade energy, hygiene, mood
4. Check health decline conditions
5. Check death conditions
6. Random event check (20% probability)
7. Special event check (varies)
8. Return updated state to frontend

### Cooldown System

Každá akce má vlastní cooldown:
- Feed: 5s
- Sleep: 5min
- Play: 20s
- Pet: 5s
- Shower: 2min
- Sing: 1min
- Heal: 3min

### Death Conditions

1. **Hunger = 100** po 24h bez jídla
2. **Health = 0** více než 2h
3. **Všechny stavy = 0** současně

### Revival System

Po smrti lze Pikachu oživit:
- Všechny stavy se resetují na 100
- Score a PikáCoiny zůstávají
- Lze hrát dále

## 🏆 Achievement System

### Typy Achievementů

1. **Milestone**: První úspěchy
   - První krůčky, Spáč, Zdravotník, Zpěvák

2. **Score**: Bodové milníky
   - Nováček (500), Expert (2500), Master (10000)

3. **Streak**: Denní série
   - Věrný majitel (7 dní), Milovník (30 dní)

4. **Secret**: Skryté úspěchy
   - T-Mobile Ambassador, Meteorite Hunter, All-In

### Unlock Logic

- Automaticky při splnění podmínek
- Check po každé akci
- Perzistentní v databázi
- Notifikace při unlock

## 🎲 Mini-hry

### 1. Code Challenge
- Drag-drop Python bloky
- Časový limit: 90s
- Reward: +100 bodů, +25 PikáCoiny

### 2. Memory Game
- Simon Says styl
- Sekvence 3-6 prvků
- Reward: Dle úspěšnosti

### 3. Feed the Pikachu
- Padající jídlo
- 60 sekund
- Reward: +1 bod per chycené

## 🌟 Speciální Eventy

### Espresso Break ☕
- Trigger: Náhodně, energie < 30
- Efekt: +30 energie, +15 nálada
- Šance: 5% každých 10s

### Meteorite 🌠
- Trigger: Ultra vzácný
- Efekt: +100 PikáCoiny!
- Šance: 0.5% každých 10s

### Ghost Mode 👻
- Trigger: V noci (22:00-06:00), nálada < 50
- Efekt: +25 nálada, zmizí na 30s
- Šance: 10% když splněno

## 🧪 Testing

### Test Structure

```
tests/
├── conftest.py           # Fixtures (app, client, test_user)
├── test_auth.py          # Auth endpoint tests
├── test_api.py           # API endpoint tests
└── test_game_logic.py    # Game mechanics tests
```

### Spuštění Testů

```bash
# Všechny testy
pytest

# S coverage
pytest --cov=app tests/

# Verbose
pytest -v

# HTML coverage report
pytest --cov=app --cov-report=html tests/
```

### Testované Komponenty

1. **Game Logic**
   - Logarithmic hunger calculation
   - State updates
   - Actions and cooldowns
   - Death conditions
   - Stats bounds

2. **Authentication**
   - Registration
   - Login/logout
   - Invalid credentials
   - Duplicate users

3. **API Endpoints**
   - Pikachu status
   - Action performance
   - Achievements
   - Leaderboard

## 🚀 Deployment

### Development

```bash
python run.py
# Runs on http://localhost:5000
```

### Production Considerations

1. **WSGI Server**: Gunicorn nebo uWSGI
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5000 run:app
   ```

2. **Database**: Migrace na PostgreSQL
   ```python
   DATABASE_URL=postgresql://user:pass@host/db
   ```

3. **Environment Variables**
   - SECRET_KEY (strong random)
   - DATABASE_URL
   - FLASK_ENV=production

4. **Security**
   - HTTPS only
   - Secure cookies
   - CSRF protection
   - Rate limiting

### Docker Deployment

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "run:app"]
```

### Heroku Deployment

```bash
heroku create pikachu-tamagotchi
heroku addons:create heroku-postgresql
git push heroku main
```

## 📊 Databáze Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Pikachus Table
```sql
CREATE TABLE pikachus (
    id INTEGER PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    name VARCHAR(80),
    hunger INTEGER DEFAULT 0,
    energy INTEGER DEFAULT 100,
    health INTEGER DEFAULT 100,
    mood INTEGER DEFAULT 100,
    hygiene INTEGER DEFAULT 100,
    pikacoins INTEGER DEFAULT 0,
    score INTEGER DEFAULT 0,
    last_update DATETIME,
    last_fed DATETIME,
    is_alive BOOLEAN DEFAULT TRUE,
    -- cooldown fields
    last_feed_action DATETIME,
    last_sleep_action DATETIME,
    -- ... atd
);
```

### Achievements Table
```sql
CREATE TABLE achievements (
    id INTEGER PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    achievement_name VARCHAR(100),
    achievement_type VARCHAR(50),
    unlocked_at DATETIME
);
```

## 🔧 Konfigurace

### Environment Variables (.env)

```bash
SECRET_KEY=your-secret-key
DATABASE_URL=sqlite:///pikachu.db
FLASK_ENV=development
FLASK_DEBUG=True
```

### Config Classes (config.py)

- **DevelopmentConfig**: Debug mode, SQLite
- **ProductionConfig**: No debug, PostgreSQL, secure cookies

## 📝 Code Style

### Python
- PEP 8 compliant
- Type hints (kde vhodné)
- Docstrings pro funkce
- Comments pro složitou logiku

### JavaScript
- ES6+ syntax
- Class-based architecture
- Async/await pro API calls
- JSDoc comments

### CSS
- BEM metodologie (kde vhodné)
- CSS custom properties
- Mobile-first approach
- Semantic naming

## 🐛 Známé Problémy a Řešení

### 1. Flask-SQLAlchemy Version
**Problém:** `AttributeError: module 'sqlalchemy' has no attribute '__all__'`
**Řešení:** Upgrade na Flask-SQLAlchemy 3.1.1+

### 2. CORS Issues
**Problém:** Frontned nemůže volat API
**Řešení:** Flask-CORS je nakonfigurováno v `app/__init__.py`

### 3. Session Persistence
**Problém:** Session se ztratí po restartu
**Řešení:** Permanent sessions jsou nastaveny (7 dní)

## 📞 Kontakt & Podpora

- **Email:** info@janmail.cz
- **GitHub:** [Repository URL]
- **Issues:** [GitHub Issues]

## 📄 License

MIT License - viz [LICENSE](LICENSE)

---

**Vytvořeno s ❤️ pomocí GitHub Copilot**
