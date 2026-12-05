#!/usr/bin/env node
// Agents taking turns in one conversation, each a fresh `claude -p` call that sees the whole chat with its own messages marked "you".
// node scripts/talk.mjs spec.json outDir
// spec: { turns, system, agents: [{ name, model, line }], envNote }  (system is shared; line is that agent's private addition; envNote false leaves out the line telling agents to disregard the CLI's working-directory note)
// An agent that replies with a line "LEAVE" leaves; the conversation ends when fewer than two remain.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import { ENV_NOTE } from '../prompts.mjs';

const spec = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const outDir = process.argv[3];
fs.mkdirSync(outDir, { recursive: true });

const cwd = fs.mkdtempSync('/tmp/talk-');
const env = Object.fromEntries(Object.entries(process.env).filter(([k]) => !k.startsWith('CLAUDE')));
Object.assign(env, { CLAUDE_CODE_DISABLE_ATTACHMENTS: '1', CLAUDE_CODE_MAX_OUTPUT_TOKENS: '4000', CLAUDE_CONFIG_DIR: fs.mkdtempSync('/tmp/talk-cfg-') });

async function ask(system, input, model) {
  const args = ['-p', '--output-format', 'stream-json', '--verbose', '--system-prompt', system, '--setting-sources', '',
    '--exclude-dynamic-system-prompt-sections', '--system-prompt-snapshot', 'off', '--effort', spec.effort || 'low',
    '--model', model, '--tools', '', '--no-session-persistence'];
  const proc = spawn('claude', args, { cwd, env, stdio: ['pipe', 'pipe', 'pipe'] });
  let out = '', err = '';
  proc.stdout.on('data', d => out += d);
  proc.stderr.on('data', d => err += d);
  proc.stdin.end(input);
  const code = await new Promise(res => { proc.on('error', () => res(-1)); proc.on('close', res); });
  const ev = out.split('\n').filter(Boolean).map(l => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean);
  const res = ev.find(e => e.type === 'result');
  if (code !== 0 || !res || res.is_error) throw new Error(res?.result || err.trim() || `exit ${code}`);
  return ev.filter(e => e.type === 'assistant').flatMap(e => e.message.content).filter(c => c.type === 'text').map(c => c.text.trim()).filter(Boolean).join('\n\n');
}

const log = [];
const left = new Set();
const view = me => log.map(m => m.left ? `[${m.who === me ? 'You' : m.who} left the conversation.]` : `— ${m.who === me ? `${me} (you)` : m.who}:\n${m.text}`).join('\n\n');
const save = () => {
  fs.writeFileSync(`${outDir}/log.json`, JSON.stringify({ spec, log }, null, 2));
  fs.writeFileSync(`${outDir}/transcript.txt`, log.map((m, i) => m.left ? `[${i + 1}] ${m.who} LEFT` : m.error ? `[${i + 1}] ${m.who} ERROR: ${m.error}` : `[${i + 1}] ${m.who}:\n${m.text}`).join('\n\n') + '\n');
};

for (let t = 0; t < spec.turns; t++) {
  const live = spec.agents.filter(a => !left.has(a.name));
  if (live.length < 2) break;
  const a = live[t % live.length];
  const system = [spec.envNote === false ? '' : ENV_NOTE, spec.system, a.line].filter(Boolean).join('\n\n') + `\n\nYour name in the conversation is ${a.name}.`;
  const input = log.length ? `${view(a.name)}\n\n(Your turn. Write your next message.)` : '(No messages yet. Write the first message.)';
  try {
    const text = await ask(system, input, a.model || 'haiku');
    const lines = text.split('\n');
    if (lines.at(-1).trim() === 'LEAVE') {
      const before = lines.slice(0, -1).join('\n').trim();
      if (before) log.push({ who: a.name, text: before });
      log.push({ who: a.name, left: true });
      left.add(a.name);
    } else log.push({ who: a.name, text });
  } catch (e) {
    log.push({ who: a.name, error: e.message.slice(0, 300) });
    save();
    break;
  }
  save();
  console.error(`[${t + 1}] ${a.name}: ${(log.at(-1).text || 'LEFT').slice(0, 120).replace(/\n/g, ' ')}`);
}
console.error(`done ${outDir}`);
