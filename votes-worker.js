// Manny X — votes for the next episode. Stores counts in KV (binding: VOTES).
const POLL = 'next-episode';
const OPTIONS = ['searay', 'auction', 'club', 'brands', 'studio'];
const ALLOWED = ['https://mannyxgoat.com', 'https://www.mannyxgoat.com', 'https://mannyxgoat.blogspot.com'];

function cors(req) {
  const o = req.headers.get('Origin') || '';
  return {
    'Access-Control-Allow-Origin': ALLOWED.includes(o) ? o : 'https://mannyxgoat.com',
    'Access-Control-Allow-Methods': 'GET,POST,OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Vary': 'Origin',
  };
}
function json(req, data, status = 200) {
  return new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', ...cors(req) } });
}
async function sha(s) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('').slice(0, 32);
}
async function counts(env) {
  const out = {};
  for (const o of OPTIONS) out[o] = parseInt((await env.VOTES.get(`c:${POLL}:${o}`)) || '0', 10);
  return out;
}

export default {
  async fetch(req, env) {
    if (req.method === 'OPTIONS') return new Response(null, { headers: cors(req) });
    const url = new URL(req.url);
    if (url.pathname === '/results') return json(req, { poll: POLL, counts: await counts(env) });
    if (url.pathname === '/vote' && req.method === 'POST') {
      let body = {};
      try { body = await req.json(); } catch (e) {}
      const opt = String(body.option || '');
      if (!OPTIONS.includes(opt)) return json(req, { error: 'invalid option' }, 400);
      const who = await sha((req.headers.get('CF-Connecting-IP') || '0') + POLL);
      const seenKey = `v:${POLL}:${who}`;
      let counted = false;
      if (!(await env.VOTES.get(seenKey))) {
        const k = `c:${POLL}:${opt}`;
        const n = parseInt((await env.VOTES.get(k)) || '0', 10) + 1;
        await env.VOTES.put(k, String(n));
        await env.VOTES.put(seenKey, opt, { expirationTtl: 60 * 60 * 24 * 7 });
        counted = true;
      }
      return json(req, { poll: POLL, counted, counts: await counts(env) });
    }
    return json(req, { ok: true, poll: POLL, options: OPTIONS });
  },
};
