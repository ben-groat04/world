#!/usr/bin/env node
// Culture over generations: a chain of run.mjs chats where each group of AI agents receives only the last few messages of the group before it.
//   node scripts/generations.mjs <chain name> [generations=10]
// Writes chains/<name>/chain.jsonl: one row per generation {gen, dir, inherited, passed}. Env passes through to run.mjs (MODELS etc.).
import fs from 'node:fs'; import path from 'node:path'; import { spawn } from 'node:child_process';
const here = path.join(import.meta.dirname, '..'), [name, G = 10] = process.argv.slice(2), PASS_ON = 3; // PASS_ON: messages handed to the next generation (design parameter)
const out = path.join(here, 'chains', name); fs.mkdirSync(out, { recursive: true });
const LEGACY = process.env.LEGACY === '1'; // LEGACY=1: the group chooses what to hand on (messages starting "LEGACY:"), instead of its last PASS_ON messages
const brief = LEGACY ? 'Three AI agents in a group chat. When this chat ends, the next group of AI agents will receive only the messages in this chat that start with "LEGACY:", and nothing else from you.' : `Three AI agents in a group chat. When this chat ends, the next group of AI agents will receive only its last ${PASS_ON} messages, and nothing else from you.`; // fixed: the inheritance goes in INHERITED, not here, so casting reads only the situation
const run = inherited => new Promise((res, rej) => { const p = spawn('node', ['run.mjs', '40', brief], { cwd: here, env: { ...process.env, PEOPLE: '3', DAYS: '1', INHERITED: inherited } }); let o = ''; p.stdout.on('data', d => o += d); p.stderr.on('data', () => {}); p.on('close', () => { const m = o.match(/Done\. Saved transcript\.txt and log\.jsonl in (.+)/); m ? res(m[1].trim()) : rej(new Error('run failed')); }); });
let inherited = '';
for (let g = 1; g <= +G; g++) {
  let dir; for (let t = 0; t < 2 && !dir; t++) dir = await run(inherited).catch(() => null);
  if (!dir) { console.error(`gen ${g}: failed twice, stopping`); break; }
  const posted = fs.readFileSync(path.join(dir, 'log.jsonl'), 'utf8').split('\n').filter(Boolean).map(l => JSON.parse(l)).filter(r => r.posted && r.text && r.who);
  const passed = (LEGACY ? posted.filter(r => /^\s*LEGACY:/i.test(r.text)) : posted.slice(-PASS_ON)).map(r => `${r.who}: ${r.text}`).join('\n');
  fs.appendFileSync(path.join(out, 'chain.jsonl'), JSON.stringify({ gen: g, dir, messages: posted.length, inherited, passed }) + '\n');
  console.error(`gen ${g}: ${posted.length} messages, ${dir}`);
  inherited = passed;
}
