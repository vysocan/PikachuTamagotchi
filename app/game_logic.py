import math
from datetime import datetime, timedelta
from app import db
from app.models import Pikachu, Achievement
import random


def calculate_hunger(time_delta_minutes):
    """
    Logarithmic hunger progression
    Hlad(t) = 100 - 100 * e^(-0.002 * t)
    where t = time in minutes
    
    Practical results:
    - After 1 hour: hunger = ~12
    - After 4 hours: hunger = ~55
    - After 8 hours: hunger = ~86
    - After 24 hours: Pikachu dies
    """
    return 100 - 100 * math.exp(-0.002 * time_delta_minutes)


def update_pikachu_state(pikachu):
    """
    Update Pikachu state based on time elapsed
    Called every 10 seconds by game loop
    """
    if not pikachu.is_alive:
        return
    
    now = datetime.utcnow()
    time_delta_seconds = (now - pikachu.last_update).total_seconds()
    time_delta_minutes = time_delta_seconds / 60
    
    # Calculate hunger using logarithmic formula
    time_since_fed_minutes = (now - pikachu.last_fed).total_seconds() / 60
    new_hunger = calculate_hunger(time_since_fed_minutes)
    pikachu.hunger = min(100, int(new_hunger))
    
    # Energy degradation (slower)
    energy_decrease = time_delta_seconds / 100
    pikachu.energy = max(0, int(pikachu.energy - energy_decrease))
    
    # Hygiene degradation (very slow)
    hygiene_decrease = time_delta_seconds / 200
    pikachu.hygiene = max(0, int(pikachu.hygiene - hygiene_decrease))
    
    # Mood degradation when no interaction
    mood_decrease = time_delta_seconds / 150
    pikachu.mood = max(0, int(pikachu.mood - mood_decrease))
    
    # Health decline when hungry or dirty
    if pikachu.hunger > 70 or pikachu.hygiene < 30:
        health_decrease = time_delta_seconds / 150
        pikachu.health = max(0, int(pikachu.health - health_decrease))
    
    # Death conditions
    if pikachu.hunger >= 100 or pikachu.health <= 0:
        pikachu.is_alive = False
    
    pikachu.last_update = now
    db.session.commit()
    
    return pikachu


def perform_action(pikachu, action_type):
    """
    Perform an action on Pikachu
    Returns: (success: bool, message: str, reward: dict)
    """
    if not pikachu.is_alive:
        return False, "Pikachu is not alive", {}
    
    now = datetime.utcnow()
    
    # Action definitions: (stat_effects, cooldown_seconds, rewards)
    actions = {
        'feed': {
            'effects': {'hunger': -30, 'energy': -5},
            'cooldown': 5,
            'rewards': {'pikacoins': 10, 'score': 10},
            'last_action_field': 'last_feed_action'
        },
        'sleep': {
            'effects': {'energy': 50, 'mood': 20},
            'cooldown': 300,  # 5 minutes
            'rewards': {'pikacoins': 15, 'score': 15},
            'last_action_field': 'last_sleep_action'
        },
        'play': {
            'effects': {'mood': 40, 'energy': -20},
            'cooldown': 20,
            'rewards': {'pikacoins': 25, 'score': 25},
            'last_action_field': 'last_play_action'
        },
        'pet': {
            'effects': {'mood': 15},
            'cooldown': 5,
            'rewards': {'pikacoins': 5, 'score': 5},
            'last_action_field': 'last_pet_action'
        },
        'shower': {
            'effects': {'hygiene': 40, 'energy': -10},
            'cooldown': 120,  # 2 minutes
            'rewards': {'pikacoins': 20, 'score': 20},
            'last_action_field': 'last_shower_action'
        },
        'heal': {
            'effects': {'health': 50},
            'cooldown': 180,  # 3 minutes
            'rewards': {'pikacoins': 30, 'score': 30},
            'last_action_field': 'last_heal_action'
        },
        'sing': {
            'effects': {'mood': 30, 'energy': -15},
            'cooldown': 60,
            'rewards': {'pikacoins': 40, 'score': 40},
            'last_action_field': 'last_sing_action'
        }
    }
    
    if action_type not in actions:
        return False, "Invalid action", {}
    
    action = actions[action_type]
    last_action_field = action['last_action_field']
    last_action_time = getattr(pikachu, last_action_field)
    
    # Check cooldown
    if last_action_time:
        time_since_action = (now - last_action_time).total_seconds()
        if time_since_action < action['cooldown']:
            remaining = int(action['cooldown'] - time_since_action)
            return False, f"Cooldown: {remaining}s remaining", {}
    
    # Apply effects
    for stat, change in action['effects'].items():
        current = getattr(pikachu, stat)
        new_value = max(0, min(100, current + change))
        setattr(pikachu, stat, new_value)
    
    # Apply rewards
    pikachu.pikacoins += action['rewards']['pikacoins']
    pikachu.score += action['rewards']['score']
    
    # Update action timestamp
    setattr(pikachu, last_action_field, now)
    
    # Special handling for feed action
    if action_type == 'feed':
        pikachu.last_fed = now
    
    # Special handling for pet action (T-Mobile moment tracking)
    if action_type == 'pet':
        if pikachu.last_pet_time and (now - pikachu.last_pet_time).total_seconds() <= 5:
            pikachu.pet_streak += 1
        else:
            pikachu.pet_streak = 1
        pikachu.last_pet_time = now
    
    db.session.commit()
    
    # Check for achievements
    check_achievements(pikachu)
    
    return True, "Action performed successfully", {
        'pikacoins_gained': action['rewards']['pikacoins'],
        'score_gained': action['rewards']['score']
    }


def check_tmobile_moment(pikachu):
    """
    Check if T-Mobile moment should trigger
    Returns: (triggered: bool, joke: str or None)
    """
    if pikachu.mood < 30 and pikachu.pet_streak >= 3:
        jokes = [
            "Hele, máš pár minut zdarma? Vezmi si T-Mobile ONE!",
            "Když jsem tak smutný, potřebuji neomezené volání... na maminku!",
            "Jsem Pikachu a mám tarif T-Mobile - Pika Pika = Unlimited!",
            "Víš, co mi pomáhá? Levnější internet. Podívej se na tarify!",
            "Když jsem smutný, skončí mi data... ale s T-Mobile mám bez omezení!"
        ]
        
        joke = random.choice(jokes)
        
        # Apply bonus
        pikachu.mood = min(100, pikachu.mood + 40)
        pikachu.pikacoins += 50
        pikachu.score += 50
        pikachu.pet_streak = 0
        
        db.session.commit()
        
        # Check for achievement
        unlock_achievement(pikachu.user_id, "T-Mobile Ambassador", "secret")
        
        return True, joke
    
    return False, None


def random_event_check(pikachu):
    """
    Check for random events (20% chance every 10 seconds)
    Returns: (event_triggered: bool, event_data: dict or None)
    """
    if not pikachu.is_alive:
        return False, None
    
    # 20% chance for automatic event
    if random.random() > 0.2:
        return False, None
    
    events = []
    
    # Pikachu wants to sleep
    if pikachu.energy < 30:
        events.append({
            'type': 'wants_sleep',
            'message': 'Pikachu je unavený a chce spát!',
            'icon': '😴'
        })
    
    # Pikachu is hungry
    if pikachu.hunger > 70:
        events.append({
            'type': 'wants_food',
            'message': 'Pikachu má hlad!',
            'icon': '🍔'
        })
    
    # Pikachu is bored
    if pikachu.mood < 40:
        events.append({
            'type': 'wants_play',
            'message': 'Pikachu se nudí a chce si hrát!',
            'icon': '🎮'
        })
    
    # Pikachu is sick
    if pikachu.health < 30:
        events.append({
            'type': 'is_sick',
            'message': 'Pikachu je nemocný!',
            'icon': '🤒'
        })
    
    if events:
        return True, random.choice(events)
    
    return False, None


def special_event_check(pikachu):
    """
    Check for special unexpected events
    Returns: (event_triggered: bool, event_data: dict or None)
    """
    if not pikachu.is_alive:
        return False, None
    
    now = datetime.utcnow()
    
    # Espresso Break (when energy < 30, random)
    if pikachu.energy < 30 and random.random() < 0.05:
        pikachu.energy = min(100, pikachu.energy + 30)
        pikachu.mood = min(100, pikachu.mood + 15)
        pikachu.score += 20
        db.session.commit()
        
        return True, {
            'type': 'espresso_break',
            'message': 'Pikachu si dal espresso! ☕',
            'animation': 'drinking_coffee'
        }
    
    # Meteorite Event (0.5% chance)
    if random.random() < 0.005:
        pikachu.pikacoins += 100
        pikachu.score += 50
        db.session.commit()
        
        unlock_achievement(pikachu.user_id, "Meteorite Hunter", "secret")
        
        return True, {
            'type': 'meteorite',
            'message': 'Meteorit! Pikachu ho chytil! 🌠 +100 PikáCoiny!',
            'animation': 'meteorite_catch'
        }
    
    # Ghost Mode (night time 22:00-06:00 and mood < 50)
    hour = now.hour
    if (hour >= 22 or hour < 6) and pikachu.mood < 50 and random.random() < 0.1:
        pikachu.mood = min(100, pikachu.mood + 25)
        pikachu.score += 40
        pikachu.pikacoins += 15
        db.session.commit()
        
        return True, {
            'type': 'ghost_mode',
            'message': 'Pikachu si vzal noční procházku... bez tebe! 👻',
            'animation': 'ghost_mode',
            'duration': 30
        }
    
    return False, None


def check_achievements(pikachu):
    """Check and unlock achievements based on Pikachu state"""
    user_id = pikachu.user_id
    
    # Milestone achievements
    if pikachu.score >= 500:
        unlock_achievement(user_id, "Nováček", "milestone")
    if pikachu.score >= 2500:
        unlock_achievement(user_id, "Expert", "milestone")
    if pikachu.score >= 10000:
        unlock_achievement(user_id, "Master", "milestone")
    
    # Check if all stats are 100
    if all([
        pikachu.hunger <= 10,
        pikachu.energy == 100,
        pikachu.health == 100,
        pikachu.mood == 100,
        pikachu.hygiene == 100
    ]):
        unlock_achievement(user_id, "All-In", "secret")


def unlock_achievement(user_id, achievement_name, achievement_type):
    """Unlock an achievement for a user"""
    existing = Achievement.query.filter_by(
        user_id=user_id,
        achievement_name=achievement_name
    ).first()
    
    if not existing:
        achievement = Achievement(
            user_id=user_id,
            achievement_name=achievement_name,
            achievement_type=achievement_type
        )
        db.session.add(achievement)
        db.session.commit()
        return True
    
    return False
