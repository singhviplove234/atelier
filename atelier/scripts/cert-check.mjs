#!/usr/bin/env node
// cert-check.mjs - reads a live site's certificate chain and says whether any
// certificate authority in it uses an ECDSA P-256 key. Read-only: one TLS
// handshake per host, nothing is sent or changed.
//
// Why: Chrome Security Team, "Keeping HTTPS Connections Safe in Chrome", 3 Dec 2026
// (blog.google, read 9 Dec 2026): "As of March 15, 2027, Chrome intends to stop
// trusting Certification Authority (CA) keys using ECDSA P-256 (secp256r1)."
//
// Usage: node cert-check.mjs <host> [<host> ...] [--json]
// Exit: 0 = no P-256 CA key in any chain, 1 = at least one, 2 = a host could not be read.
import tls from 'node:tls';

const args = process.argv.slice(2);
const asJson = args.includes('--json');
const hosts = args.filter(a => !a.startsWith('--')).map(h => h.replace(/^https?:\/\//, '').replace(/\/.*$/, ''));
if (!hosts.length) { console.error('usage: node cert-check.mjs <host> [<host> ...] [--json]'); process.exit(2); }

const isP256 = c => c && (c.nistCurve === 'P-256' || c.asn1Curve === 'prime256v1');
const keyOf = c => c.nistCurve ? `ECDSA ${c.nistCurve}` : c.asn1Curve ? `ECDSA ${c.asn1Curve}` : c.bits ? `RSA ${c.bits}` : 'unknown';
const nameOf = c => (c.subject && (c.subject.CN || c.subject.O)) || '(no name)';

function chainOf(host, port = 443) {
  return new Promise(resolve => {
    const [h, p] = host.split(':');
    const sock = tls.connect({ host: h, port: Number(p) || port, servername: h, ca: process.env.CERT_CHECK_CA ? [process.env.CERT_CHECK_CA] : undefined, timeout: 15000 }, () => {
      const out = []; const seen = new Set(); let c = sock.getPeerCertificate(true);
      while (c && c.fingerprint256 && !seen.has(c.fingerprint256)) {
        seen.add(c.fingerprint256);
        out.push({ name: nameOf(c), key: keyOf(c), p256: isP256(c), ca: out.length > 0, until: c.valid_to });
        c = c.issuerCertificate;
      }
      sock.end(); resolve({ host, chain: out });
    });
    sock.on('timeout', () => { sock.destroy(); resolve({ host, error: 'timed out' }); });
    sock.on('error', e => resolve({ host, error: e.code || e.message }));
  });
}

const results = [];
for (const h of hosts) results.push(await chainOf(h));
let bad = false, unread = false;
for (const r of results) {
  if (r.error) { unread = true; r.verdict = 'not read'; continue; }
  const caP256 = r.chain.filter(c => c.ca && c.p256);
  r.verdict = caP256.length ? 'FAIL' : 'pass';
  r.note = caP256.length ? `a certificate authority in the chain uses an ECDSA P-256 key: ${caP256.map(c => c.name).join(', ')}`
    : (r.chain[0] && r.chain[0].p256 ? 'no P-256 authority key; the site\'s own key is P-256 (allowed, but Google encourages moving it)' : 'no P-256 key in the chain');
  if (caP256.length) bad = true;
}
if (asJson) console.log(JSON.stringify(results, null, 2));
else for (const r of results) {
  console.log(`\n${r.host}: ${r.verdict}${r.error ? ' (' + r.error + ')' : ''}`);
  if (r.chain) { r.chain.forEach((c, i) => console.log(`  ${i === 0 ? 'site     ' : 'authority'}  ${c.key.padEnd(14)} ${c.name}  (until ${c.until})`)); console.log(`  ${r.note}`); }
}
process.exit(bad ? 1 : unread ? 2 : 0);
