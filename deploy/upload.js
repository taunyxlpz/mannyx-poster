// Run in the Cloudflare tab on .../workers/services/update/mannyxgoat-site/production
// Set COMMIT first. Every file gets its Content-Type from manifest.json; nothing untyped is uploaded.
const COMMIT = 'PUT_COMMIT_SHA_HERE';
const base = `https://raw.githubusercontent.com/taunyxlpz/mannyx-poster/${COMMIT}/prod-release/`;
const m = await fetch(base + 'manifest.json').then(r => r.json());
const dt = new DataTransfer();
for (const f of m.files) {
  const buf = await fetch(base + encodeURIComponent(f.name)).then(r => { if (!r.ok) throw f.name + ' ' + r.status; return r.arrayBuffer(); });
  if (buf.byteLength !== f.bytes) throw 'size mismatch ' + f.name;
  if (!f.type) throw 'no type ' + f.name;
  dt.items.add(new File([buf], f.name, { type: f.type }));
}
const inp = document.querySelector('input[type=file]');
inp.files = dt.files; inp.dispatchEvent(new Event('change', { bubbles: true }));
await new Promise(r => setTimeout(r, 6000));
const ok = new RegExp(`Uploading ${m.files.length} total`).test(document.body.innerText);
ok ? `READY: ${m.files.length} typed files staged — review, then press Deploy` : 'STOP: upload count does not match';
