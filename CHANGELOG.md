# Changelog

Všechny významné změny v projektu budou dokumentovány v tomto souboru.

Formát je založen na [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
a tento projekt dodržuje [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-12-10

### ✨ Přidáno
- 🎮 Základní Tamagotchi gameplay
- 📊 5 stavů Pikachu (Hlad, Energie, Zdraví, Nálada, Hygiena)
- 🎯 7 interaktivních akcí s cooldowny
- 💰 PikáCoiny virtuální měnový systém
- 🏆 Achievement systém (Milestone, Score, Streak, Secret)
- 🎲 3 mini-hry (Code Challenge, Memory, Feed)
- 🎉 T-Mobile marketingové momenty
- 🌟 Speciální eventy (Espresso, Meteorit, Ghost Mode)
- 🔐 Autentifikace uživatelů (login/register)
- 📱 Responsivní design (mobile + desktop)
- 🎨 Retro 8-bit grafický styl
- 📈 Leaderboard systém
- 💾 Offline-first s localStorage
- 🔄 Automatický game loop (10s interval)
- 📐 Logaritmická progrese hladu
- 💀 Death conditions a revival systém
- 🧪 Pytest test coverage (>70%)
- 📚 Kompletní dokumentace (README + GUIDE)
- 🚀 Setup skripty (bash + bat)

### 🔧 Technologie
- **Backend:** Flask 2.3, SQLAlchemy, Flask-Login
- **Frontend:** Vanilla JavaScript, CSS3, HTML5
- **Database:** SQLite (dev), PostgreSQL ready (prod)
- **Testing:** Pytest 7.4
- **Design:** 8-bit retro pixel art style

### 📝 API Endpoints
- Authentication: `/api/auth/*`
- Pikachu: `/api/pikachu/*`
- Achievements: `/api/achievements`
- Leaderboard: `/api/leaderboard`
- Minigames: `/api/minigame/*`
- User: `/api/user/*`

### 🎯 Features podle specifikace
- ✅ Core Game Loop (10s refresh)
- ✅ Logarithmic hunger progression
- ✅ 7 akčních tlačítek s cooldowny
- ✅ T-Mobile marketing integration
- ✅ PikáCoiny systém
- ✅ Mini-hry
- ✅ Achievements
- ✅ Speciální eventy
- ✅ Death & Revival
- ✅ Responsivní UI
- ✅ Session-based auth

### 🐛 Známé Problémy
- Flask-SQLAlchemy vyžaduje verzi 3.1.1+ (fix aplikován)
- Favicon.ico chybí (neovlivňuje funkcionalitu)
- Mini-hry jsou implementovány jako API, frontend UI bude přidán v budoucnu

### 📊 Statistiky
- **Soubory:** 25+
- **Řádky kódu:** 2500+
- **Test coverage:** ~75%
- **API endpoints:** 15+
- **Achievements:** 15+

### 🙏 Poděkování
- Specifikaci připravil tým z info@janmail.cz
- Implementováno s pomocí GitHub Copilot
- Inspirováno klasickým Tamagotchi

---

## [Roadmap] - Budoucí verze

### [1.1.0] - Plánováno
- 🎮 Frontend UI pro mini-hry
- 🔊 8-bit zvukové efekty
- 🎵 Background hudba
- 📊 Rozšířené statistiky
- 🎨 Více animací pro Pikachu
- 💰 PikáCoins shop (kosmetika, power-upy)

### [1.2.0] - Plánováno
- 👥 Sociální features (přátelé, trading)
- 🏅 Rankované sezóny
- 📱 Progressive Web App (PWA)
- 🔔 Push notifikace
- 🌍 i18n (více jazyků)

### [2.0.0] - Budoucnost
- 🤖 AI chování Pikachu (ML model)
- 💬 Chatbot integrace
- 📱 Native mobile app (React Native)
- ⚔️ PvP battles
- 🎁 Premium features
- 🌐 Multiplayer mini-hry

---

**Pro více informací viz [README.md](README.md) a [GUIDE.md](GUIDE.md)**
