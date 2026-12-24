// Tạo ảnh Pinterest 1000x1500 cho một bài.
// Dùng: node tao-anh.mjs <bai.json> <anh.png>
// Có "photo" (đường dẫn ảnh) thì ảnh nằm nửa trên, chữ nằm nửa dưới.
// bai.json: {"id":"V4","photo":"anh.jpg","topic":"...","content":"...","brand":"Tên dự án","footer":["dòng 1","dòng 2"],"logo":"đường dẫn"}
// Không có "logo" hoặc để trống thì ảnh không có logo.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { pathToFileURL } from 'node:url';
import { execFileSync } from 'node:child_process';

const [, , src, out] = process.argv;
if (!src || !out) { console.error('Dùng: node tao-anh.mjs <bai.json> <anh.png>'); process.exit(2); }
const p = JSON.parse(fs.readFileSync(src, 'utf8').replace(/^\uFEFF/, ''));
if (!p.topic) { console.error('Bài chưa có chủ đề (topic).'); process.exit(2); }
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => '&#' + c.charCodeAt(0) + ';');
const logo = String(p.logo || '');
if (logo && !fs.existsSync(logo)) { console.error('Không thấy logo ' + logo); process.exit(2); }
// câu dẫn: câu đầu của bài, bỏ link
const plain = String(p.content || '').replace(/\[([^\]]+)\]\([^)]*\)/g, '$1').replace(/⏩\uFE0F?/g, '').replace(/https?:\/\/\S+/g, '').replace(/\s+/g, ' ').trim();
let lead = (plain.match(/^.{20,170}?[.!?](?=\s|$)/) || [''])[0];
const seed = [...String(p.id || p.topic)].reduce((a, c) => (a * 31 + c.charCodeAt(0)) >>> 0, 7);
const [bg, ink, hot] = [['#ffe03d', '#14120b', '#d5190f'], ['#14120b', '#fff8dc', '#ffe03d'], ['#d5190f', '#ffffff', '#ffe03d'], ['#f6f1df', '#14120b', '#d5190f']][seed % 4];
const photo = p.photo && path.resolve(path.dirname(path.resolve(src)), p.photo);
if (photo && !fs.existsSync(photo)) { console.error("Không thấy ảnh " + photo); process.exit(2); }
const n = p.topic.length, size = n < 28 ? 118 : n < 45 ? 100 : n < 70 ? 84 : 68;
const foot = (p.footer || []).map(x => `<div>${esc(x)}</div>`).join('');
const html = `<!doctype html><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0}html,body{width:1000px;height:1500px;overflow:hidden}
body{background:${bg};color:${ink};font-family:"Segoe UI",sans-serif;font-weight:600;padding:80px;display:flex;flex-direction:column}
.top{display:flex;align-items:center;gap:28px;font-size:38px;font-weight:800}.top img{width:120px;height:120px;border-radius:50%;object-fit:contain;background:#fff}
h1{font-size:${size}px;line-height:1.16;font-weight:800;text-wrap:balance;margin:auto 0 44px}
.bar{width:170px;height:16px;background:${hot};margin-bottom:44px}
p{font-size:39px;line-height:1.45;margin-bottom:auto}
.f{border-top:5px solid ${ink};padding-top:34px;font-size:32px;line-height:1.5}
${photo ? `body{padding:0 70px 56px}.ph{width:1000px;height:750px;margin:0 -70px 40px;object-fit:cover;flex:none}h1{font-size:${Math.round(size * .68)}px;margin:auto 0 28px}.bar{height:12px;margin-bottom:28px}p{font-size:33px;margin-bottom:auto}.top{font-size:32px;gap:20px}.top img{width:76px;height:76px}.f{padding-top:22px;font-size:28px}` : ''}
</style>${photo ? `<img class="ph" src="${pathToFileURL(photo)}">` : ''}<div class="top">${logo ? `<img src="${pathToFileURL(logo)}">` : ''}<span>${esc(p.brand || '')}</span></div>
<h1>${esc(p.topic)}</h1><div class="bar"></div><p>${esc(lead)}</p><div class="f">${foot}</div>`;
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'anh-'));
const page = path.join(tmp, 'a.html');
fs.writeFileSync(page, html);
const exe = [
  path.join(process.env['ProgramFiles(x86)'] || '', 'Microsoft/Edge/Application/msedge.exe'),
  path.join(process.env.ProgramFiles || '', 'Google/Chrome/Application/chrome.exe'),
].find(f => fs.existsSync(f));
if (!exe) { console.error('Không thấy Edge hoặc Chrome để tạo ảnh.'); process.exit(1); }
const dst = path.resolve(out);
fs.rmSync(dst, { force: true });
execFileSync(exe, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', `--user-data-dir=${path.join(tmp, 'u')}`, '--window-size=1000,1500', '--virtual-time-budget=3000', `--screenshot=${dst}`, pathToFileURL(page).href], { stdio: 'ignore', timeout: 60000 });
for (let i = 0; i < 40 && !fs.existsSync(dst); i++) await new Promise(r => setTimeout(r, 250));
try { fs.rmSync(tmp, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); } catch {}
if (!fs.existsSync(dst)) { console.error('Chưa tạo được ảnh.'); process.exit(1); }
console.log(`${dst} ${fs.statSync(dst).size} byte`);
