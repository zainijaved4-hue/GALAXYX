 GalaxyX — Space Exploration Website

A fully static Flask website for space exploration with CSS-only animations.

## Tech Stack
- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3 (CSS-only animations, no JavaScript)
- **Fonts**: Google Fonts (Orbitron + Exo 2)

## Pages
- **Home** (`/`) — Hero with animated star field & orbit rings, stats strip, feature cards
- **About Space** (`/about`) — Galaxies, planets, black holes, stars + exploration history timeline
- **Missions** (`/missions`) — Apollo, Mars Rovers, Artemis Program, Future missions
- **Planets** (`/planets`) — All 8 planets with distance, temperature, moons, and facts
- **Gallery** (`/gallery`) — Space images with Wikimedia-sourced NASA/ESA photos
- **Contact** (`/contact`) — Contact form with Flask flash messages, social icons

## Setup & Run

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app**:
   ```bash
   python app.py
   ```

3. **Open in browser**:
   ```
   http://localhost:5000
   ```

## Features
- Fully responsive (mobile-first)
- CSS-only star field animations (3 parallax layers + nebula gradients)
- CSS-only orbit ring animations on home hero
- CSS-only hamburger menu for mobile
- Dark space aesthetic with cyan/gold accent palette
- Flask flash messages for contact form feedback
- Planet cards with CSS floating animations
- No JavaScript required
