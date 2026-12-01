import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const appDir = resolve(here, "..");
const html = readFileSync(resolve(appDir, "index.html"), "utf8");
const css = readFileSync(resolve(appDir, "styles.css"), "utf8");
const js = readFileSync(resolve(appDir, "app.js"), "utf8");

test("HTML loads the local stylesheet and application script", () => {
  assert.match(html, /href=["']styles\.css["']/);
  assert.match(html, /src=["']app\.js["']/);
  assert.doesNotMatch(html, /<script[^>]+src=["']https?:/i);
});

test("all statically referenced DOM IDs exist in the page", () => {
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

test("responsive and reduced-motion styles are present", () => {
  assert.match(css, /@media\s*\(max-width:\s*680px\)/);
  assert.match(css, /prefers-reduced-motion:\s*reduce/);
});
