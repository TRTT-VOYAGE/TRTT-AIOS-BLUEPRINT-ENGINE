# TRTT World Racing — SaaS-style MVP

A zero-backend, mobile-friendly browser racing prototype built with plain HTML, CSS and JavaScript. No build step, package manager, API key or paid service is required.

## Run locally
Open `index.html` in a modern browser, or serve this folder with any static file server. GitHub Pages can host the folder after the repository owner configures or confirms the Pages source.

## Included in this MVP
- Responsive racing dashboard and navigation
- Canvas-based arcade racing loop with traffic, steering, collisions, timer and distance target
- Keyboard and touch steering controls; pause/resume
- Three selectable circuits with distinct visual palettes and difficulty labels
- Three cars, unlockable progression and three upgrade tracks
- Credits earned from races, driver callsign, local race history and leaderboard
- Local browser persistence with a reset control
- No external runtime dependencies; Google Fonts are optional visual enhancement

## Honest product boundary
This is a playable frontend prototype, not a production multi-user SaaS. Authentication, cloud profiles, server-side score validation, online multiplayer, payment processing, anti-cheat, analytics and hosted APIs are not implemented. Browser-local data can be cleared or modified by the player and is not shared across devices.

## Controls
- Desktop: Left/Right arrows or A/D to steer; Space to pause
- Mobile: on-screen left/right steering controls
- Press **Start Engine** to begin; reach the circuit distance target or finish the 75-second session

## Data and privacy
The app stores only the driver's chosen callsign, credits, unlocked cars, upgrades and race history in this browser's localStorage. It does not send this information to a server. The optional Google Fonts stylesheet makes a request to Google Fonts when online; the app remains usable if fonts are unavailable.

## Verification checklist
- [ ] Open `index.html` on desktop and Android Chrome
- [ ] Start, steer, pause, resume and finish a race
- [ ] Confirm credits and race history persist after refresh
- [ ] Unlock a car and purchase upgrades
- [ ] Confirm all views fit a narrow mobile viewport
- [ ] Test with localStorage disabled and with reduced-motion enabled

## Next production milestones
1. Add a backend API and database for accounts, cloud saves and authoritative race results.
2. Add secure authentication, server-side validation, abuse controls and account deletion/export.
3. Add multiplayer only after server-authoritative simulation and moderation are designed.
4. Add payment or subscriptions only after a real value proposition and legal/privacy review.
5. Add automated browser tests and device QA before public launch.

© 2026 TRTT Voyage. Original TRTT World Racing prototype.
