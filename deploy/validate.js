// Run on https://mannyxgoat.com right after every deploy (any page). Set COMMIT to the release commit.
// PASS = every file has the right status and Content-Type. FAIL = roll back immediately (RUNBOOK step 6).
const COMMIT = 'PUT_COMMIT_SHA_HERE';
const m = await fetch(`https://raw.githubusercontent.com/taunyxlpz/mannyx-poster/${COMMIT}/prod-release/manifest.json`).then(r => r.json());
const fails = [];
for (const f of m.files.filter(f => f.path)) {
  const r = await fetch(f.path + (f.path.includes('?') ? '&' : '?') + 'v=' + Date.now(), { cache: 'no-store' });
  const t = (r.headers.get('content-type') || '').split(';')[0].trim();
  if (r.status !== 200 || t !== f.type) fails.push(`${f.path} → ${r.status} ${t || '(none)'} (expected ${f.type})`);
}
const nf = await fetch('/no-such-page-' + Date.now()); if (nf.status !== 404) fails.push('404 page returns ' + nf.status);
const home = await fetch('/', { cache: 'no-store' }).then(r => r.text());
if (/name="robots" content="noindex/.test(home)) fails.push('production has noindex');
fails.length ? 'FAIL — ROLL BACK NOW:\n' + fails.join('\n') : `PASS: ${m.files.filter(f => f.path).length} files, types and status correct; 404 ok; indexable`;
