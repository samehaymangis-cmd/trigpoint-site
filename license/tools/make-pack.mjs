/* Prepares one app version's full content for the license server.
   Input: a JSON file {"ver":"2.7.4","data":{"CONTENT":...,"VISUALS":...,"AUDIO":{"k":"..."}}}
          (the same "data" object the app's license maker puts inside a .baseline license file).
   Output, in the folder given (default ./pack-out):
     <app>-<ver>.deflate   the content, deflated once (the server never compresses at request time)
     <app>-<ver>.meta.json {crc, len} of that content
   and prints the three wrangler commands that upload it and make it the current version.
   Run:  node license/tools/make-pack.mjs <app-id> <full.json> [out-folder]
   The JSON holds the paid content: keep it off GitHub and off the website. */
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { deflateRawSync, crc32, constants } from 'node:zlib';
import { join } from 'node:path';
const [app, file, out = 'pack-out'] = process.argv.slice(2);
if (!app || !file) { console.error('usage: node make-pack.mjs <app-id> <full.json> [out-folder]'); process.exit(1); }
const src = JSON.parse(readFileSync(file, 'utf8'));
if (!src.ver || !src.data || !src.data.CONTENT) { console.error('need {"ver":..., "data":{"CONTENT":...}}'); process.exit(1); }
const rest = Buffer.from(`"ver":${JSON.stringify(String(src.ver))},"data":${JSON.stringify(src.data)}}`, 'utf8');
const deflated = deflateRawSync(rest, { level: constants.Z_BEST_COMPRESSION });
const meta = { crc: crc32(rest), len: rest.length };
mkdirSync(out, { recursive: true });
const base = join(out, `${app}-${src.ver}`);
writeFileSync(base + '.deflate', deflated);
writeFileSync(base + '.meta.json', JSON.stringify(meta));
console.log(`content ${rest.length} bytes -> ${deflated.length} bytes deflated (KV limit 25 MiB)`);
console.log('\nUpload (from the license folder, after "npx wrangler login"):');
console.log(`npx wrangler kv key put --binding PACKS "pack:${app}:${src.ver}" --path "${base}.deflate" --remote`);
console.log(`npx wrangler kv key put --binding PACKS "meta:${app}:${src.ver}" '${JSON.stringify(meta)}' --remote`);
console.log(`npx wrangler kv key put --binding PACKS "current:${app}" "${src.ver}" --remote`);
