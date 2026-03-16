# 🎮 GamerHub | Premium Web Gaming Platform

GamerHub is a state-of-the-art, glassmorphism-inspired web gaming platform built with Django. It offers a curated collection of high-quality, native gambling and arcade games with a premium aesthetic designed to WOW users.

![GamerHub Banner](/Users/aunghtuthtuthtay/.gemini/antigravity/brain/7bd2499a-6b9b-4d8f-8b67-0d976328b4d7/home_page_slots_1773635705901.png)

## 🚀 Vision
GamerHub aims to bridge the gap between simple browser games and premium casino-grade experiences. With a focus on **visual excellence**, **smooth performance**, and **user engagement**, GamerHub is ready for the future of social gaming.

## ✨ Key Features
- **Premium UI/UX**: Deep dark mode, neon accents, and glassmorphism components.
- **Native Gambling Suite**: High-quality internal implementation of Slots, Roulette, and Dice (no external APIs required).
- **Pro Arcade Games**: Classic favorites like Snake and Tic-Tac-Toe, redesigned with a modern twist.
- **Global Leaderboard**: Competitive score tracking and player rankings.
- **Secure Architecture**: Built on robust Django security practices with environment-based configuration.

## 🛠 Tech Stack
| Component | Technology |
| :--- | :--- |
| **Backend** | Django 4.2+ (Python) |
| **Frontend** | Vanilla JS, CSS3 (Custom Glassmorphism), Bootstrap 5 |
| **Database** | SQLite (Dev) / PostgreSQL (Prod Ready) |
| **Styling** | Modern HSL Palettes, Neon Glow FX |

## 📥 Quick Start

1. **Clone & Setup**:
   ```bash
   git clone https://github.com/Aung223-ai/Online-Game-Platform.git
   cd Online-Game-Platform
   python -m venv venv
   source venv/bin/activate  # Or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

2. **Configure Environment**:
   Create a `.env` file in the root:
   ```env
   SECRET_KEY='your-secret-key'
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   ```

3. **Initialize Database**:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. **Launch**:
   ```bash
   python manage.py runserver
   ```

---
*Built with ❤️ by GamerHub Engineering Team.*
