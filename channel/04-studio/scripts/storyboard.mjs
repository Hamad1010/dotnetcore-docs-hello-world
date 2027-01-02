// The «sketchbook» look: an episode's storyboard.py draws its pages into 03-episodes/<EP>/sketch/ (git-ignored). Every
// script that shows an episode calls this first, so the pages are always the storyboard's latest.
import fs from 'fs';
import path from 'path';
import {spawnSync} from 'child_process';

const newest = (dir) => fs.readdirSync(dir).filter((f) => f.endsWith('.py')).reduce((t, f) => Math.max(t, fs.statSync(path.join(dir, f)).mtimeMs), 0);

export const drawPages = (episodes, episodeId) => {
  const board = path.join(episodes, episodeId, 'storyboard.py');
  if (!fs.existsSync(board)) return;
  const tools = path.resolve(episodes, '../06-tools/sketch');
  const out = path.join(episodes, episodeId, 'sketch');
  const pages = fs.existsSync(out) ? fs.readdirSync(out).filter((f) => f.endsWith('.json')) : [];
  const made = pages.length ? Math.min(...pages.map((f) => fs.statSync(path.join(out, f)).mtimeMs)) : 0;
  if (made > Math.max(fs.statSync(board).mtimeMs, newest(tools))) return;
  const t = Date.now();
  const r = spawnSync('python3', [board, ...(process.env.PAGES ? [process.env.PAGES] : [])], {env: {...process.env, PYTHONPATH: tools}, stdio: ['ignore', 'inherit', 'inherit']});
  if (r.status !== 0) process.exit(r.status ?? 1);
  console.log(`✓ pages drawn (${Math.round((Date.now() - t) / 1000)}s)`);
};
