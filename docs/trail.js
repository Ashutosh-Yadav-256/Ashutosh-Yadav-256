"use strict";

const snapshotUrl = "https://raw.githubusercontent.com/Ashutosh-Yadav-256/Ashutosh-Yadav-256/main/docs/winter-data.json";
const pollInterval = 30_000;
const number = new Intl.NumberFormat("en-US");
const dateTime = new Intl.DateTimeFormat("en-IN", {
  dateStyle: "medium", timeStyle: "short", timeZone: "Asia/Kolkata"
});
const byId = (id) => document.getElementById(id);
const stops = document.querySelector(".stops");
const track = document.querySelector(".track");
const progress = document.querySelector("progress");
let snapshot;
let selected;

function tick() {
  const target = Date.parse(byId("midnight").dateTime);
  const remaining = Math.max(0, Math.ceil((target - Date.now()) / 1000));
  const values = [Math.floor(remaining / 86400), Math.floor(remaining / 3600) % 24,
    Math.floor(remaining / 60) % 60, remaining % 60];
  ["days", "hours", "minutes", "seconds"].forEach((id, i) => {
    byId(id).textContent = String(values[i]).padStart(2, "0");
  });
  byId("celebration").hidden = remaining > 0;
}

function selectMilestone(value) {
  selected = value;
  const reached = value <= snapshot.contributions;
  const label = number.format(value);
  for (const button of stops.children) {
    button.setAttribute("aria-pressed", String(Number(button.dataset.value) === value));
  }
  byId("checkpoint").textContent = reached
    ? label + " checkpoint reached."
    : number.format(value - snapshot.contributions) + " contributions to the " + label + " checkpoint.";
}

function display(data) {
  if (snapshot && Date.parse(snapshot.updatedAt) >= Date.parse(data.updatedAt)) return;
  const goal = data.milestones.at(-1);
  const total = data.contributions;
  const next = data.milestones.find((mark) => mark > total);
  snapshot = data;
  byId("total").textContent = number.format(total);
  byId("next").textContent = next === undefined ? "50K reached!" :
    number.format(next - total) + " to the " + (next / 1000) + "K checkpoint";
  progress.max = goal;
  progress.value = Math.min(total, goal);
  track.style.setProperty("--position", (100 * progress.value / goal) + "%");
  byId("snapshot-time").textContent = " · Last changed " + dateTime.format(new Date(data.updatedAt)) + " IST";
  stops.replaceChildren(...data.milestones.map((value) => {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = (value / 1000) + "K";
    button.dataset.value = value;
    button.dataset.reached = value <= total;
    button.setAttribute("aria-pressed", "false");
    button.addEventListener("click", () => selectMilestone(value));
    return button;
  }));
  if (selected !== undefined) selectMilestone(selected);
}

async function load(url) {
  const response = await fetch(url, {cache: "no-store"});
  if (!response.ok) throw new Error("Contribution data is unavailable.");
  const data = await response.json();
  if (!Number.isInteger(data.contributions) || data.contributions < 0 ||
      !Array.isArray(data.milestones) || !data.milestones.length || !Number.isFinite(Date.parse(data.updatedAt))) {
    throw new Error("Invalid contribution data.");
  }
  display(data);
}

function refresh() {
  const url = new URL(snapshotUrl);
  url.searchParams.set("poll", String(Math.floor(Date.now() / pollInterval)));
  return load(url).catch(() => {
    if (!snapshot) byId("next").textContent = "GitHub data is temporarily unavailable.";
  });
}

const snow = byId("snow");
for (let i = 0; i < 34; i++) {
  const flake = document.createElement("i");
  flake.style.left = ((i * 29.7) % 100) + "%";
  flake.style.setProperty("--size", (2 + i % 4) + "px");
  flake.style.setProperty("--alpha", String(.18 + (i % 4) * .12));
  flake.style.setProperty("--speed", (14 + i % 11) + "s");
  flake.style.setProperty("--delay", (-i * .69) + "s");
  snow.append(flake);
}

tick();
setInterval(tick, 1000);
load("./winter-data.json").catch(() => undefined);
refresh();
document.addEventListener("visibilitychange", () => {
  if (!document.hidden) refresh();
});
setInterval(() => { if (!document.hidden) refresh(); }, pollInterval);
