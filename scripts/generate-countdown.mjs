import { writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";

const yearStart = Date.parse("2026-01-01T00:00:00+05:30");
const midnight = Date.parse("2027-01-01T00:00:00+05:30");
const syncFormat = new Intl.DateTimeFormat("en-GB", {
  timeZone: "Asia/Kolkata",
  day: "2-digit",
  month: "short",
  hour: "2-digit",
  minute: "2-digit",
  hourCycle: "h23",
});

export function renderCountdown(now = Date.now()) {
  const remaining = Math.max(0, Math.ceil((midnight - now) / 60_000));
  const done = remaining === 0;
  const progress = Math.max(0, Math.min(1, (now - yearStart) / (midnight - yearStart)));
  const values = [Math.floor(remaining / 1440), Math.floor(remaining / 60) % 24, remaining % 60];
  const headline = done ? "HAPPY NEW YEAR 2027" : "New Year 2027";
  const time = Object.fromEntries(syncFormat.formatToParts(Math.min(now, midnight)).map(({ type, value }) => [type, value]));
  const digits = ["DAYS", "HOURS", "MINS"].map((unit, index) => {
    const x = 650 + index * 173;
    const value = String(values[index]).padStart(2, "0");
    return [
      '<g transform="translate(' + x + ' 53)">',
      '<rect width="152" height="111" rx="10" fill="#0D1322" stroke="#1E293B"/>',
      '<text x="76" y="61" class="digits">' + value + '</text>',
      '<text x="76" y="88" class="unit">' + unit + '</text>',
      '</g>',
    ].join("");
  }).join("\n  ");
  const snow = Array.from({ length: 54 }, (_, i) => {
    const x = (i * 239 + 47) % 1200;
    const y = (i * 71 + 11) % 234;
    return '<circle cx="' + x + '" cy="' + y + '" r="' + (i % 6 === 0 ? 1.8 : 1) + '"/>';
  }).join("");
  const completion = done ? "100" : (Math.floor(progress * 1000) / 10).toFixed(1);
  const elapsedBar = (500 * progress).toFixed(2);
  const description = done
    ? "Happy New Year 2027. The countdown has reached zero."
    : values[0] + " days, " + values[1] + " hours and " + values[2] + " minutes until midnight India time.";

  return '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="240" viewBox="0 0 1200 240" role="img" aria-labelledby="title desc">\n' +
'<title id="title">' + headline + '</title>\n' +
'<desc id="desc">' + description + '</desc>\n' +
'<defs>\n' +
'  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0v24" fill="none" stroke="#1E293B" opacity=".46"/></pattern>\n' +
'  <linearGradient id="waxFill"><stop stop-color="#F5D061"/><stop offset="1" stop-color="#F43F5E"/></linearGradient>\n' +
'  <filter id="crayon" x="-10%" y="-25%" width="120%" height="150%"><feTurbulence type="fractalNoise" baseFrequency=".084" numOctaves="3" seed="27" result="grain"/><feDisplacementMap in="SourceGraphic" in2="grain" scale="1.2" xChannelSelector="R" yChannelSelector="G"/></filter>\n' +
'  <clipPath id="frame"><rect x="1" y="1" width="1198" height="238" rx="14"/></clipPath>\n' +
'</defs>\n' +
'<style>\n' +
'  .meta,.unit,.digits{font-family:ui-monospace,Consolas,monospace;font-variant-numeric:tabular-nums}\n' +
'  .meta,.unit{fill:#A9B8CE;font-size:14px;font-weight:600;letter-spacing:1.65px}\n' +
'  .label{fill:#F5D061}\n' +
'  .unit,.digits{text-anchor:middle}\n' +
'  .digits{font-size:56px;font-weight:700;fill:#F4F6FB}\n' +
'  .headline{font:750 52px system-ui,-apple-system,sans-serif;letter-spacing:-2px;fill:#F2F5FC}\n' +
'  .flake{animation:fall 8s linear infinite}\n' +
'  @keyframes fall{from{transform:translateY(-16px);opacity:.15}to{transform:translate(9px,36px);opacity:.42}}\n' +
'  @media(prefers-reduced-motion:reduce){.flake{animation:none}}\n' +
'</style>\n' +
'<g clip-path="url(#frame)">\n' +
'  <rect width="1200" height="240" fill="#090D16"/>\n' +
'  <rect width="1200" height="240" fill="url(#grid)"/>\n' +
'  <g class="flake" fill="#B5DDF4" opacity=".28">' + snow + '</g>\n' +
'  <path d="M91 31l4.2 13.6 12.1-6.9-6.8 12.4 13.5 4.1-13.5 4.1 6.8 12.4-12.1-6.9L91 77l-4.2-13.2-12.2 6.9 6.9-12.4-13.5-4.1 13.5-4.1-6.9-12.4 12.2 6.9Z" fill="#F5D061" filter="url(#crayon)"/>\n' +
'  <text x="126" y="58" class="meta label">WINTER 2026 → 2027</text>\n' +
'  <text x="67" y="126" class="headline">' + headline + '</text>\n' +
'  <text x="69" y="158" class="meta">2026 ELAPSED</text>\n' +
'  <text x="569" y="158" text-anchor="end" class="meta label">' + completion + '%</text>\n' +
'  <rect x="69" y="174" width="500" height="7" rx="3.5" fill="#1E293B"/>\n' +
'  <rect x="69" y="174" width="' + elapsedBar + '" height="7" rx="3.5" fill="url(#waxFill)" filter="url(#crayon)"/>\n' +
'  ' + digits + '\n' +
'  <text x="650" y="190" class="meta">JAN 1 · 00:00 IST</text>\n' +
'  <path d="M68 205h1100" stroke="#1E293B"/>\n' +
'  <text x="69" y="224" class="meta">SYNCED ' + time.day + ' ' + time.month.toUpperCase() + ' · ' + time.hour + ':' + time.minute + ' IST</text>\n' +
'  <text x="1168" y="224" text-anchor="end" class="meta label">OPEN LIVE COUNTDOWN →</text>\n' +
'</g>\n' +
'<rect x="1" y="1" width="1198" height="238" rx="14" fill="none" stroke="#806F48" stroke-width="1.4" filter="url(#crayon)"/>\n' +
'</svg>\n';
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  writeFileSync(new URL("../assets/countdown-2027.svg", import.meta.url), renderCountdown(), "utf8");
}
