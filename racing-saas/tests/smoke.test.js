import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const { collisionResponse } = require("../physics.js");

const here = dirname(fileURLToPath(import.meta.url));
const appDir = resolve(here, "..");
const html = readFileSync(resolve(appDir, "index.html"), "utf8");
const css = readFileSync(resolve(appDir, "styles.css"), "utf8");
const js = readFileSync(resolve(appDir, "app.js"), "utf8");
const pwa = readFileSync(resolve(appDir, "pwa.js"), "utf8");
const sw = readFileSync(resolve(appDir, "sw.js"), "utf8");
const manifest = JSON.parse(readFileSync(resolve(appDir, "manifest.webmanifest"), "utf8"));

test("HTML loads local app assets and declares an installable manifest", () => {
  for (const token of ['href="styles.css"', 'src="physics.js"', 'src="app.js"', 'src="pwa.js"', 'rel="manifest"', 'id="installApp"', 'id="connectionStatus"']) {
    assert.ok(html.includes(token), "Missing HTML integration: " + token);
  }
  assert.doesNotMatch(html, /<script[^>]+src=["']https?:/i);
});

test("all statically referenced application DOM IDs exist", () => {
  const ids = new Set([...html.matchAll(/\bid=["']([^"']+)["']/g)].map(match => match[1]));
  const references = [...js.matchAll(/\$\(\s*["']([^"']+)["']\s*\)/g)].map(match => match[1]);
  const missing = [...new Set(references.filter(id => !ids.has(id)))];
  assert.deepEqual(missing, [], "Missing DOM IDs: " + missing.join(", "));
});

test("navigation targets have matching view sections", () => {
  const targets = [...html.matchAll(/data-view=["']([^"']+)["']/g)].map(match => match[1]);
  for (const target of new Set(targets)) {
    assert.ok(html.includes('id="view-' + target + '"') || html.includes("id='view-" + target + "'"), "Missing view section: " + target);
  }
});

test("racing loop, garage progression and local persistence are present", () => {
  for (const token of ["function startRace()", "function finishRace()", "function pauseRace()", "function chooseCar(", "function buyUpgrade(", "localStorage", "requestAnimationFrame"]) {
    assert.ok(js.includes(token), "Expected feature not found: " + token);
  }
});

test("PWA manifest has a relative, same-origin standalone launch configuration", () => {
  assert.equal(manifest.name, "TRTT World Racing");
  assert.equal(manifest.start_url, "./index.html");
  assert.equal(manifest.scope, "./");
  assert.equal(manifest.display, "standalone");
  assert.ok(manifest.icons.some(icon => icon.src === "./icon.svg"));
});

test("service worker provides offline navigation fallback and versioned cache cleanup", () => {
  assert.match(sw, /addAll\(APP_SHELL\)/);
  assert.match(sw, /caches\.keys\(\)/);
  assert.match(sw, /offline\.html/);
  assert.match(sw, /request\.mode\s*===\s*["']navigate["']/);
  assert.match(sw, /request\.method\s*!==\s*["']GET["']/);
});

test("tyre grip upgrades reduce collision speed loss and lateral drift", () => {
  const stock = collisionResponse(58);
  const upgraded = collisionResponse(78);
  assert.equal(stock.speedLoss, 35);
  assert.equal(upgraded.speedLoss, 28);
  assert.ok(upgraded.drift < stock.drift);
  assert.ok(collisionResponse(100).speedLoss < upgraded.speedLoss);
});

test("install and connection controls are wired without assuming browser support", () => {
  assert.match(pwa, /beforeinstallprompt/);
  assert.match(pwa, /appinstalled/);
  assert.match(pwa, /navigator\.serviceWorker/);
  assert.match(pwa, /addEventListener\(["']offline["']/);
  assert.match(pwa, /addEventListener\(["']online["']/);
});

test("responsive and reduced-motion styles are present", () => {
  assert.match(css, /@media\s*\(max-width:\s*680px\)/);
  assert.match(css, /prefers-reduced-motion:\s*reduce/);
});

test("service-worker cache writes extend the fetch event lifetime", () => {
  const cacheWrites = [...sw.matchAll(/event\\.waitUntil\\(\\s*caches\\.open\\(CACHE_NAME\\)\\.then\\(cache => cache\\.put\\(request, copy\\)\\)\\s*\\)/g)];
  assert.equal(cacheWrites.length, 2, "Both navigation and static cache writes must be awaited by the service worker event");
});
