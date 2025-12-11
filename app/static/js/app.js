// Pikachu Tamagotchi - Main Application
class PikachuTamagotchi {
    constructor() {
        this.apiBase = '/api';
        this.gameLoopInterval = null;
        this.cooldownTimers = {};
        this.currentUser = null;
        this.pikachu = null;
        
        // Audio context for 8-bit sounds
        this.audioContext = null;
        this.soundEnabled = true;
        
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.checkAuthStatus();
        this.initAudio();
    }

    // 8-bit Sound System
    initAudio() {
        try {
            this.audioContext = new (window.AudioContext || window.webkitAudioContext)();
        } catch (e) {
            console.warn('Web Audio API not supported');
            this.soundEnabled = false;
        }
    }

    playSound(action) {
        if (!this.soundEnabled || !this.audioContext) return;

        const now = this.audioContext.currentTime;
        const oscillator = this.audioContext.createOscillator();
        const gainNode = this.audioContext.createGain();

        oscillator.connect(gainNode);
        gainNode.connect(this.audioContext.destination);

        // Define 8-bit sounds for each action
        const sounds = {
            'feed': { type: 'square', freq: [392, 523, 659], duration: 0.15 },
            'sleep': { type: 'sine', freq: [523, 392, 330, 262], duration: 0.2 },
            'play': { type: 'square', freq: [659, 784, 988, 1047], duration: 0.1 },
            'pet': { type: 'sine', freq: [784, 880], duration: 0.08 },
            'shower': { type: 'triangle', freq: [330, 392, 330, 392], duration: 0.12 },
            'heal': { type: 'sine', freq: [523, 659, 784, 1047], duration: 0.15 },
            'sing': { type: 'square', freq: [523, 587, 659, 784, 880], duration: 0.18 }
        };

        const sound = sounds[action] || { type: 'square', freq: [440], duration: 0.1 };
        
        oscillator.type = sound.type;
        
        // Play sequence of notes
        let time = now;
        sound.freq.forEach((freq, i) => {
            const osc = this.audioContext.createOscillator();
            const gain = this.audioContext.createGain();
            
            osc.connect(gain);
            gain.connect(this.audioContext.destination);
            
            osc.type = sound.type;
            osc.frequency.setValueAtTime(freq, time);
            
            gain.gain.setValueAtTime(0.3, time);
            gain.gain.exponentialRampToValueAtTime(0.01, time + sound.duration);
            
            osc.start(time);
            osc.stop(time + sound.duration);
            
            time += sound.duration;
        });
    }

    // Authentication
    async checkAuthStatus() {
        try {
            const response = await fetch(`${this.apiBase}/auth/status`);
            const data = await response.json();
            
            if (data.authenticated) {
                this.currentUser = data.user;
                await this.loadGame();
            } else {
                this.showScreen('auth-screen');
            }
        } catch (error) {
            console.error('Auth check failed:', error);
            this.showScreen('auth-screen');
        }
    }

    async login(username, password) {
        try {
            const response = await fetch(`${this.apiBase}/auth/login`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, password })
            });
            
            const data = await response.json();
            
            if (response.ok) {
                this.currentUser = data.user;
                this.showNotification('Přihlášení úspěšné!', 'success');
                await this.loadGame();
            } else {
                this.showNotification(data.error, 'error');
            }
        } catch (error) {
            this.showNotification('Chyba při přihlášení', 'error');
        }
    }

    async register(username, password, pikachuName) {
        try {
            const response = await fetch(`${this.apiBase}/auth/register`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ 
                    username, 
                    password,
                    pikachu_name: pikachuName
                })
            });
            
            const data = await response.json();
            
            if (response.ok) {
                this.currentUser = data.user;
                this.showNotification('Registrace úspěšná!', 'success');
                await this.loadGame();
            } else {
                this.showNotification(data.error, 'error');
            }
        } catch (error) {
            this.showNotification('Chyba při registraci', 'error');
        }
    }

    async logout() {
        try {
            await fetch(`${this.apiBase}/auth/logout`, { method: 'POST' });
            this.stopGameLoop();
            this.currentUser = null;
            this.pikachu = null;
            this.showScreen('auth-screen');
            this.showNotification('Odhlášení úspěšné', 'info');
        } catch (error) {
            this.showNotification('Chyba při odhlášení', 'error');
        }
    }

    // Game Logic
    async loadGame() {
        try {
            const response = await fetch(`${this.apiBase}/pikachu/status`);
            const data = await response.json();
            
            if (response.ok) {
                this.pikachu = data;
                this.updateUI();
                this.showScreen('game-screen');
                this.startGameLoop();
                
                // Check for events
                if (data.event) {
                    this.handleEvent(data.event);
                }
                if (data.special_event) {
                    this.handleSpecialEvent(data.special_event);
                }
            } else {
                this.showNotification('Chyba při načítání hry', 'error');
            }
        } catch (error) {
            console.error('Load game failed:', error);
            this.showNotification('Chyba při načítání hry', 'error');
        }
    }

    startGameLoop() {
        // Update every 10 seconds
        this.gameLoopInterval = setInterval(() => {
            this.updatePikachuStatus();
        }, 10000);
        
        // Also update cooldown timers every second
        setInterval(() => {
            this.updateCooldownTimers();
        }, 1000);
    }

    stopGameLoop() {
        if (this.gameLoopInterval) {
            clearInterval(this.gameLoopInterval);
            this.gameLoopInterval = null;
        }
    }

    async updatePikachuStatus() {
        try {
            const response = await fetch(`${this.apiBase}/pikachu/status`);
            const data = await response.json();
            
            if (response.ok) {
                this.pikachu = data;
                this.updateUI();
                
                // Check for events
                if (data.event) {
                    this.handleEvent(data.event);
                }
                if (data.special_event) {
                    this.handleSpecialEvent(data.special_event);
                }
            }
        } catch (error) {
            console.error('Update status failed:', error);
        }
    }

    async performAction(action) {
        try {
            // Play sound immediately for better UX
            this.playSound(action);
            
            const response = await fetch(`${this.apiBase}/pikachu/action`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ action })
            });
            
            const data = await response.json();
            
            if (response.ok) {
                this.pikachu.stats = data.stats;
                this.pikachu.pikacoins = data.pikacoins;
                this.pikachu.score = data.score;
                
                this.updateUI();
                this.showNotification(data.message, 'success');
                
                if (data.reward) {
                    this.showReward(data.reward);
                }
                
                // Check for T-Mobile moment
                if (data.tmobile_moment && data.tmobile_moment.triggered) {
                    this.showTMobileJoke(data.tmobile_moment.joke);
                }
                
                // Add animation
                this.animatePikachu(action);
                
            } else {
                this.showNotification(data.error, 'error');
            }
        } catch (error) {
            this.showNotification('Chyba při provádění akce', 'error');
        }
    }

    // UI Updates
    updateUI() {
        if (!this.pikachu) return;
        
        // Update username
        document.getElementById('username-display').textContent = this.currentUser.username;
        document.getElementById('pikachu-name-display').textContent = this.pikachu.name;
        
        // Update stats
        this.updateStatBar('health', this.pikachu.stats.health);
        this.updateStatBar('hunger', this.pikachu.stats.hunger);
        this.updateStatBar('energy', this.pikachu.stats.energy);
        this.updateStatBar('mood', this.pikachu.stats.mood);
        this.updateStatBar('hygiene', this.pikachu.stats.hygiene);
        
        // Update currency
        document.getElementById('pikacoins-display').textContent = this.pikachu.pikacoins;
        document.getElementById('score-display').textContent = this.pikachu.score;
        
        // Update Pikachu sprite
        const sprite = document.getElementById('pikachu-sprite');
        if (this.pikachu.is_alive) {
            sprite.classList.remove('dead');
            sprite.classList.add('alive');
        } else {
            sprite.classList.remove('alive');
            sprite.classList.add('dead');
            this.showDeathScreen();
        }
        
        // Update status text
        this.updateStatusText();
    }

    updateStatBar(stat, value) {
        const bar = document.getElementById(`${stat}-bar`);
        const valueDisplay = document.getElementById(`${stat}-value`);
        
        bar.style.width = `${value}%`;
        valueDisplay.textContent = `${value}%`;
        
        // Color coding
        if (value > 70) {
            bar.style.background = '#00FF00';
        } else if (value > 30) {
            bar.style.background = '#FFD700';
        } else {
            bar.style.background = '#FF0000';
        }
    }

    updateStatusText() {
        const statusText = document.getElementById('pikachu-status-text');
        const stats = this.pikachu.stats;
        
        if (!this.pikachu.is_alive) {
            statusText.textContent = '💀 Pikachu zemřel...';
            statusText.style.color = '#FF0000';
            return;
        }
        
        // Priority messages
        if (stats.health < 30) {
            statusText.textContent = '🤒 Pikachu je nemocný!';
            statusText.style.color = '#FF0000';
        } else if (stats.hunger > 70) {
            statusText.textContent = '🍔 Pikachu má hlad!';
            statusText.style.color = '#FF0000';
        } else if (stats.energy < 30) {
            statusText.textContent = '😴 Pikachu je unavený!';
            statusText.style.color = '#FFD700';
        } else if (stats.mood < 40) {
            statusText.textContent = '😢 Pikachu je smutný!';
            statusText.style.color = '#FFD700';
        } else if (stats.hygiene < 30) {
            statusText.textContent = '🚿 Pikachu potřebuje sprchu!';
            statusText.style.color = '#FFD700';
        } else {
            statusText.textContent = '😊 Pikachu je šťastný!';
            statusText.style.color = '#00FF00';
        }
    }

    updateCooldownTimers() {
        // This would need server-side cooldown info
        // For now, implement client-side tracking
    }

    // Animations
    animatePikachu(action) {
        const sprite = document.getElementById('pikachu-sprite');
        
        // Remove all animation classes
        sprite.classList.remove('singing', 'playing', 'eating', 'sleeping');
        
        // Add specific animation
        switch(action) {
            case 'sing':
                sprite.classList.add('singing');
                setTimeout(() => sprite.classList.remove('singing'), 3000);
                break;
            case 'play':
                sprite.classList.add('playing');
                setTimeout(() => sprite.classList.remove('playing'), 2000);
                break;
            case 'feed':
                sprite.classList.add('eating');
                setTimeout(() => sprite.classList.remove('eating'), 2000);
                break;
            case 'sleep':
                sprite.classList.add('sleeping');
                setTimeout(() => sprite.classList.remove('sleeping'), 3000);
                break;
        }
    }

    // Event Handlers
    handleEvent(event) {
        this.showNotification(`${event.icon} ${event.message}`, 'info');
    }

    handleSpecialEvent(event) {
        const modal = document.getElementById('modal');
        const modalBody = document.getElementById('modal-body');
        
        let content = `<h2 style="margin-bottom: 20px;">${event.message}</h2>`;
        
        if (event.type === 'meteorite') {
            content += '<p>🎉 Gratulace! Chytil jsi vzácný meteorit!</p>';
        } else if (event.type === 'espresso_break') {
            content += '<p>☕ Pikachu si dal pauzu na espresso!</p>';
        } else if (event.type === 'ghost_mode') {
            content += '<p>👻 Pikachu zmizel na chvíli...</p>';
        }
        
        modalBody.innerHTML = content;
        modal.classList.add('active');
    }

    showTMobileJoke(joke) {
        const modal = document.getElementById('modal');
        const modalBody = document.getElementById('modal-body');
        
        modalBody.innerHTML = `
            <h2 style="margin-bottom: 20px; color: #FF1493;">T-Mobile Moment! 💖</h2>
            <div style="background: #FFFACD; padding: 20px; border: 3px solid #000; border-radius: 5px; font-size: 10px;">
                "${joke}"
            </div>
            <p style="margin-top: 20px; font-size: 8px;">+40 Nálada | +50 PikáCoiny | +50 Bodů</p>
        `;
        
        modal.classList.add('active');
    }

    showDeathScreen() {
        const modal = document.getElementById('modal');
        const modalBody = document.getElementById('modal-body');
        
        modalBody.innerHTML = `
            <h2 style="margin-bottom: 20px; color: #FF0000;">💀 GAME OVER 💀</h2>
            <p style="margin-bottom: 20px;">Tvůj Pikachu zemřel...</p>
            <p style="margin-bottom: 20px; font-size: 8px;">Finální skóre: ${this.pikachu.score}</p>
            <button class="btn btn-primary" onclick="app.revivePikachu()">Oživit Pikachu</button>
        `;
        
        modal.classList.add('active');
    }

    async revivePikachu() {
        try {
            const response = await fetch(`${this.apiBase}/pikachu/revive`, {
                method: 'POST'
            });
            
            if (response.ok) {
                this.closeModal();
                await this.loadGame();
                this.showNotification('Pikachu ožil! 🎉', 'success');
            }
        } catch (error) {
            this.showNotification('Chyba při oživování', 'error');
        }
    }

    showReward(reward) {
        if (reward.pikacoins_gained > 0) {
            this.showNotification(`+${reward.pikacoins_gained} PikáCoiny!`, 'success');
        }
        if (reward.score_gained > 0) {
            this.showNotification(`+${reward.score_gained} Bodů!`, 'success');
        }
    }

    // Achievements
    async showAchievements() {
        try {
            const response = await fetch(`${this.apiBase}/achievements`);
            const data = await response.json();
            
            const modal = document.getElementById('modal');
            const modalBody = document.getElementById('modal-body');
            
            let content = '<h2 style="margin-bottom: 20px;">🏆 Achievementy</h2>';
            content += '<div style="max-height: 400px; overflow-y: auto;">';
            
            if (data.achievements.length > 0) {
                data.achievements.forEach(a => {
                    content += `
                        <div style="background: #FFFACD; padding: 10px; margin-bottom: 10px; border: 3px solid #000; border-radius: 5px;">
                            <strong>${a.name}</strong>
                            <div style="font-size: 7px; margin-top: 5px;">
                                ${a.type} • ${new Date(a.unlocked_at).toLocaleDateString('cs-CZ')}
                            </div>
                        </div>
                    `;
                });
            } else {
                content += '<p>Zatím žádné achievementy...</p>';
            }
            
            content += '</div>';
            modalBody.innerHTML = content;
            modal.classList.add('active');
        } catch (error) {
            this.showNotification('Chyba při načítání achievementů', 'error');
        }
    }

    async showLeaderboard() {
        try {
            const response = await fetch(`${this.apiBase}/leaderboard`);
            const data = await response.json();
            
            const modal = document.getElementById('modal');
            const modalBody = document.getElementById('modal-body');
            
            let content = '<h2 style="margin-bottom: 20px;">📊 Leaderboard</h2>';
            content += '<div style="max-height: 400px; overflow-y: auto;">';
            
            if (data.leaderboard.length > 0) {
                data.leaderboard.forEach(entry => {
                    const medalEmoji = entry.rank === 1 ? '🥇' : entry.rank === 2 ? '🥈' : entry.rank === 3 ? '🥉' : '🏅';
                    content += `
                        <div style="background: #FFFACD; padding: 10px; margin-bottom: 10px; border: 3px solid #000; border-radius: 5px; display: flex; justify-content: space-between;">
                            <span>${medalEmoji} #${entry.rank} ${entry.username}</span>
                            <span>${entry.score} bodů</span>
                        </div>
                    `;
                });
            } else {
                content += '<p>Zatím žádné záznamy...</p>';
            }
            
            content += '</div>';
            modalBody.innerHTML = content;
            modal.classList.add('active');
        } catch (error) {
            this.showNotification('Chyba při načítání leaderboardu', 'error');
        }
    }

    // UI Helpers
    showScreen(screenId) {
        document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
        document.getElementById(screenId).classList.add('active');
    }

    showNotification(message, type = 'info') {
        const container = document.getElementById('notification-container');
        const notification = document.createElement('div');
        notification.className = `notification ${type}`;
        notification.textContent = message;
        
        container.appendChild(notification);
        
        setTimeout(() => {
            notification.remove();
        }, 3000);
    }

    closeModal() {
        document.getElementById('modal').classList.remove('active');
    }

    // Event Listeners
    setupEventListeners() {
        // Auth forms
        document.getElementById('login-form').querySelector('form').addEventListener('submit', (e) => {
            e.preventDefault();
            const username = document.getElementById('login-username').value;
            const password = document.getElementById('login-password').value;
            this.login(username, password);
        });

        document.getElementById('register-form').querySelector('form').addEventListener('submit', (e) => {
            e.preventDefault();
            const username = document.getElementById('register-username').value;
            const password = document.getElementById('register-password').value;
            const pikachuName = document.getElementById('pikachu-name').value;
            this.register(username, password, pikachuName);
        });

        // Form switchers
        document.getElementById('show-register').addEventListener('click', (e) => {
            e.preventDefault();
            document.getElementById('login-form').classList.remove('active');
            document.getElementById('register-form').classList.add('active');
        });

        document.getElementById('show-login').addEventListener('click', (e) => {
            e.preventDefault();
            document.getElementById('register-form').classList.remove('active');
            document.getElementById('login-form').classList.add('active');
        });

        // Logout
        document.getElementById('logout-btn').addEventListener('click', () => {
            this.logout();
        });

        // Action buttons
        document.querySelectorAll('.btn-action').forEach(btn => {
            const action = btn.dataset.action;
            if (action) {
                btn.addEventListener('click', () => {
                    this.performAction(action);
                });
            }
        });

        // Achievements
        document.getElementById('achievements-btn').addEventListener('click', () => {
            this.showAchievements();
        });

        // Leaderboard
        document.getElementById('leaderboard-btn').addEventListener('click', () => {
            this.showLeaderboard();
        });

        // Modal close
        document.querySelector('.modal-close').addEventListener('click', () => {
            this.closeModal();
        });

        document.getElementById('modal').addEventListener('click', (e) => {
            if (e.target.id === 'modal') {
                this.closeModal();
            }
        });
    }
}

// Initialize app
const app = new PikachuTamagotchi();
