# Pikachu Tamagotchi - Webová Aplikace

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3-green.svg)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Interaktivní webová aplikace ve stylu klasického Tamagotchi s retro 8-bit grafickou stylizací. Hráč se stará o virtuálního růžového Pikachu, sleduje jeho potřeby a rozvíjí jej skrze různé interakce.

![Pikachu Tamagotchi](docs/screenshot.png)

## ✨ Hlavní Features

- 🎮 **Klasický Tamagotchi gameplay** - Starání se o virtuálního mazlíčka
- 📊 **5 základních stavů** - Hlad, Energie, Zdraví, Nálada, Hygiena
- 🎯 **7 interaktivních akcí** - Krmení, Spánek, Hraní, Pohladění, Sprcha, Zpěv, Léčení
- 💰 **PikáCoiny systém** - Virtuální měna pro odměny
- 🏆 **Achievements systém** - Milestone, Score, Streak a Secret achievementy
- 🎲 **Mini-hry** - Code Challenge, Memory Game, Feed the Pikachu
- 🎉 **Speciální eventy** - T-Mobile momenty, Meteorit, Ghost Mode a další
- 📱 **Responsivní design** - Funguje na mobilu i desktopu
- 🎨 **Retro 8-bit styl** - Nostalgická pixel art grafika

## 🚀 Rychlý Start

### Prerekvizity

- Python 3.8 nebo vyšší
- pip (Python package manager)
- Virtuální prostředí (doporučeno)

### Instalace

1. **Klonování repozitáře**
```bash
git clone https://github.com/yourusername/pikachu-tamagotchi.git
cd pikachu-tamagotchi
```

2. **Vytvoření virtuálního prostředí**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Instalace závislostí**
```bash
pip install -r requirements.txt
```

4. **Konfigurace prostředí**
```bash
# Vytvořte .env soubor (zkopírujte z .env.example)
cp .env.example .env

# Editujte .env a nastavte SECRET_KEY
```

5. **Spuštění aplikace**
```bash
python run.py
```

6. **Otevřete prohlížeč**
```
http://localhost:5000
```

## 🎮 Jak Hrát

### Registrace a Přihlášení

1. Otevřete aplikaci v prohlížeči
2. Klikněte na "Registruj se"
3. Zadejte username, heslo a jméno pro Pikachu
4. Po registraci budete automaticky přihlášeni

### Starost o Pikachu

#### Stavy (0-100)
- ❤️ **Zdraví** - Klesá při vysokém hladu nebo špatné hygieně
- 🍔 **Hlad** - Roste logaritmicky, Pikachu zemře po 24h bez jídla
- ⚡ **Energie** - Klesá při aktivitách, obnovuje se spánkem
- 😊 **Nálada** - Klesá bez interakcí, zvyšuje se hraním
- 🚿 **Hygiena** - Degraduje postupně, čistí se sprchováním

#### Akce
- **🍔 Krmit** - Snižuje hlad (-30), -5 energie | Cooldown: 5s
- **😴 Spát** - Zvyšuje energii (+50), +20 nálada | Cooldown: 5 min
- **🎮 Hrát** - Zvyšuje náladu (+40), -20 energie | Cooldown: 20s
- **👋 Pohladit** - +15 nálada | Cooldown: 5s
- **🚿 Sprcha** - +40 hygiena, -10 energie | Cooldown: 2 min
- **🎤 Zpívat** - +30 nálada, -15 energie | Cooldown: 1 min
- **💊 Léčit** - +50 zdraví | Cooldown: 3 min

### PikáCoiny 💰

Získávejte PikáCoiny prováděním akcí:
- Krmení: +10
- Pohladění: +5
- Hraní: +25
- Zpívání: +40
- Speciální eventy: +50-100

### T-Mobile Momenty 📱

Když je Pikachu smutný (nálada < 30) a pohladíte jej 3x za sebou (do 5 sekund):
- Zobrazí se náhodný vtip z T-Mobile
- +40 nálada, +50 PikáCoiny, +50 bodů
- Speciální animace

### Speciální Eventy 🎉

- ☕ **Espresso Break** - Pikachu si sám dá espresso (+30 energie)
- 🌠 **Meteorit** - Chyťte meteorit (+100 PikáCoiny!)
- 👻 **Ghost Mode** - Noční procházka (22:00-06:00)
- 🍕 **Pizza Party** - Party s přáteli
- 🤔 **Existential Crisis** - Filosofické zamyšlení

### Achievements 🏆

#### Milestone
- 🏆 První krůčky - První krmení
- 🏆 Nováček - 500 bodů
- 🏆 Expert - 2500 bodů
- 🏆 Master - 10000 bodů

#### Secret
- 🔓 T-Mobile Ambassador - Objevte všechny T-Mobile vtipy
- 🔓 Meteorite Hunter - Chyťte 3 meteority
- 🔓 All-In - Všechny stavy na 100 současně

## 🏗️ Architektura

### Backend (Flask)

```
app/
├── __init__.py          # Flask app factory
├── models.py            # Database models (User, Pikachu, Achievement)
├── game_logic.py        # Core game mechanics
├── auth/
│   ├── __init__.py
│   └── routes.py        # Authentication endpoints
├── api/
│   ├── __init__.py
│   ├── pikachu.py       # Pikachu endpoints
│   ├── achievements.py  # Achievement endpoints
│   ├── minigames.py     # Minigame endpoints
│   └── user.py          # User endpoints
└── main/
    └── __init__.py      # Main routes
```

### Frontend (Vanilla JS)

```
app/
├── templates/
│   └── index.html       # Single page application
└── static/
    ├── css/
    │   └── style.css    # Retro 8-bit styling
    └── js/
        └── app.js       # Main application logic
```

### API Endpoints

#### Authentication
- `POST /api/auth/register` - Registrace nového uživatele
- `POST /api/auth/login` - Přihlášení
- `POST /api/auth/logout` - Odhlášení
- `GET /api/auth/status` - Kontrola přihlášení

#### Pikachu
- `GET /api/pikachu/status` - Získání stavu Pikachu
- `POST /api/pikachu/action` - Provedení akce
- `POST /api/pikachu/save` - Uložení stavu
- `GET /api/pikachu/stats` - Statistiky
- `POST /api/pikachu/revive` - Oživení Pikachu

#### Achievements & Leaderboard
- `GET /api/achievements` - Všechny achievementy
- `GET /api/leaderboard` - Žebříček

#### Minigames
- `POST /api/minigame/start` - Spustit mini-hru
- `POST /api/minigame/submit` - Odeslat výsledek

## 🧪 Testování

### Spuštění testů

```bash
# Všechny testy
pytest

# S pokrytím
pytest --cov=app tests/

# Konkrétní test soubor
pytest tests/test_game_logic.py

# Verbose výstup
pytest -v
```

### Test Coverage

```bash
pytest --cov=app --cov-report=html tests/
# Otevřete htmlcov/index.html v prohlížeči
```

## 🎨 Customizace

### Barvy (CSS Proměnné)

```css
:root {
    --pink-primary: #FF69B4;
    --pink-dark: #FF1493;
    --yellow: #FFD700;
    --blue: #0047AB;
    --cream: #FFFACD;
}
```

### Game Loop Interval

V `config.py`:
```python
GAME_LOOP_INTERVAL = 10  # sekund
```

## 📊 Databáze

### SQLite (Development)

Automaticky se vytvoří `pikachu.db` v root adresáři.

### PostgreSQL (Production)

Nastavte v `.env`:
```
DATABASE_URL=postgresql://user:password@localhost/pikachu_db
```

## 🚢 Deployment

### Heroku

```bash
heroku create pikachu-tamagotchi
heroku addons:create heroku-postgresql:hobby-dev
git push heroku main
heroku run flask db upgrade
```

### Docker

```bash
docker build -t pikachu-tamagotchi .
docker run -p 5000:5000 pikachu-tamagotchi
```

## 🤝 Přispívání

1. Fork projektu
2. Vytvořte feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit změny (`git commit -m 'Add some AmazingFeature'`)
4. Push do branch (`git push origin feature/AmazingFeature`)
5. Otevřete Pull Request

## 📝 License

Tento projekt je licencován pod MIT License - viz [LICENSE](LICENSE) soubor.

## 👥 Autoři

- **Váš Tým** - *Initial work*

## 🙏 Poděkování

- Inspirováno klasickým Tamagotchi
- Retro 8-bit design inspirace
- Flask & SQLAlchemy komunita
- GitHub Copilot za asistenci

## 📞 Kontakt

- GitHub: [@yourusername](https://github.com/yourusername)
- Email: info@janmail.cz

## 🗺️ Roadmap

- [ ] Progressive Web App (PWA)
- [ ] Push notifikace
- [ ] Více mini-her
- [ ] Sociální features (trading, battles)
- [ ] AI chování Pikachu
- [ ] Mobile aplikace (React Native)
- [ ] Více druhů virtuálních mazlíčků

---

**Užijte si starání o svého Pikachu! ⚡💖**
