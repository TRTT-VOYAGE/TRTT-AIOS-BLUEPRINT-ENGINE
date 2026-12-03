# TRTT World Racing

A family-friendly, browser-first arcade racing experience by TRTT Voyage.

## Current MVP

- Responsive overview, race, garage, events, leaderboard and driver profile views.
- Canvas arcade racing with AI traffic, steering, collisions, speed, distance, timer, pause/resume and race rewards.
- Desktop keyboard and mobile touch steering.
- Three circuits, three cars, unlockable vehicles, credits and vehicle upgrades.
- Device-local driver profile, race history and leaderboard.
- Installable Progressive Web App shell with a versioned service-worker cache and offline navigation fallback.
- No build step, framework, paid dependency, API key or backend required.

## Run locally

Serve this directory over HTTP (service workers do not run from file URLs):

~~~sh
cd racing-saas
python3 -m http.server 8080
~~~

Open http://localhost:8080. On supported browsers, use INSTALL APP when the browser offers installation. The app shell can be loaded offline after its first successful visit.

## Privacy and data boundary

- Driver profile, progression, race history and leaderboard are stored in the current browser local storage.
- No account, telemetry endpoint, payment flow or personal-data upload is implemented.
- Clearing browser site data may erase local progress. The in-app reset clears only this game's local data.
- The service worker caches only same-origin application-shell files. Third-party web fonts are not cached.

## Product scope — honest status

This is an offline-capable browser MVP, not production multi-user SaaS. Cloud accounts/saves, authoritative server-side scores, online multiplayer, anti-cheat, payments, analytics and cross-device sync are not implemented. Real-browser gameplay, Android device QA, install prompts across browser vendors and GitHub Pages deployment must be tested separately.

## Quality checks

~~~sh
node --check physics.js
node --check app.js
node --check pwa.js
node --check sw.js
node --test tests/smoke.test.js
~~~

GitHub Actions runs syntax checks and zero-dependency smoke tests for changes under racing-saas/.

© 2026 TRTT Voyage. Designed with ♥ by TRTT Voyage.


## Publish from a selected GitHub branch

This repository includes an owner-controlled GitHub Pages publisher.

1. Merge the publisher workflow into the repository's default branch first.
2. Open **Actions → Publish TRTT World Racing from selected branch → Run workflow**.
3. Enter the exact source branch (for example, `main` or `feature/my-game-update`).
4. Type exactly `I APPROVE TRTT WORLD RACING PUBLISH` and run the workflow.
5. The workflow checks the selected branch, runs JavaScript syntax checks and smoke tests, stages only `racing-saas/`, then publishes it to:

   https://trtt-voyage.github.io/TRTT-WORLD-RACING/

**Important:** GitHub Pages serves one live site for this repository. Publishing a feature branch replaces the currently live game with that branch's build. This workflow is manual-only; pushing or merging a branch does not publish automatically. Choose the branch and approve each publication deliberately.

The game uses relative asset, manifest and service-worker paths so it can run from the repository's project-site URL. The workflow does not deploy backend/server files or enable cloud services.
