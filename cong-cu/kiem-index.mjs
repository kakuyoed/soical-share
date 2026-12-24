// Chọn link tới lượt tra index trên Google. Chỉ đọc file, không ghi gì.
// Dùng: node kiem-index.mjs <mã dự án> projects.txt posts.txt channels.txt idx.txt
// Bốn file là kết quả db_list lưu ra file (as_file) của projects, posts, channels, idx. Chưa có idx thì ghi "-".
import fs from 'fs';
const doc = f => f === '-' || !f ? [] : fs.readFileSync(f, 'utf8').split('\n').map(x => x.trim()).filter(x => x.startsWith('{')).map(x => { try { return JSON.parse(x) } catch { return {} } }).filter(x => x.id && x.data);
const ID = process.argv[2], [pj, ps, cs, ix] = process.argv.slice(3).map(doc);
if (!pj || !ps || !cs) { console.error('Dùng: node kiem-index.mjs <mã dự án> projects.txt posts.txt channels.txt idx.txt'); process.exit(1) }
const J = pj.find(x => x.id === ID)?.data; if (!J) { console.error('Không thấy dự án ' + ID); process.exit(1) }
// phải giống hàm hk trong app
export const hk = u => { let a = 5381, b = 52711; for (let i = 0; i < u.length; i++) { const c = u.charCodeAt(i); a = (a * 33 ^ c) >>> 0; b = (b * 31 + c) >>> 0 } return 'l' + a.toString(36) + b.toString(36) };
const ok = u => /^https?:\/\/\S+$/.test(u || ''), NGAY = 864e5, TUAN = 6, now = Date.now(), cach = d => d ? (now - new Date(d)) / NGAY : 1e9;
const all = new Map(), them = (u, gui, dang) => { if (ok(u) && !all.has(u)) all.set(u, { u, gui: gui?.u === u ? gui.at : '', dang }) };
ps.filter(p => p.data.status === 'posted').forEach(p => them(p.data.url, p.data.idx, p.data.postedAt || p.data.date));
them(J.links?.H?.url, J.idx?.[hk(J.links?.H?.url || '')]); ps.filter(p => p.data.kind === 'share').forEach(p => them(p.data.link, J.idx?.[hk(p.data.link || '')]));
cs.filter(c => !c.data.off).forEach(c => { const u = J.links?.[c.id]?.url || c.data.url; them(u, c.data.idx) });
const kq = Object.fromEntries((ix || []).map(x => [x.id, x])), yc = new Set(J.gq?.us || []);
const gan = [...all.values()].map(l => { const k = hk(l.u), r = kq[k]?.data, tra = r?.at ? cach(r.at) : 1e9; let uu = 9;
  if (yc.has(l.u)) uu = 0;                                               // bạn bấm Tra index
  else if (r?.s !== 'yes' && l.gui && cach(l.gui) >= 3 && tra >= TUAN) uu = 1; // đã gửi index từ 3 ngày
  else if (!r) uu = 2;                                                   // chưa tra lần nào
  else if (r?.s === 'no' && tra >= TUAN) uu = 3;
  else if (r?.s === 'yes' && tra >= TUAN) uu = 4;                        // xem còn trên Google không
  return { ...l, k, tra, uu, ver: kq[k]?.version } }).filter(l => l.uu < 9).sort((a, b) => a.uu - b.uu || b.tra - a.tra);
const lay = gan.slice(0, 20).map(l => { let g = l.u.replace(/^https?:\/\/(www\.|m\.)?/, '').replace(/[?#].*$/, '').replace(/\/$/, ''), q = 'site:' + g;
  const yt = l.u.match(/(?:youtu\.be\/|[?&]v=|\/shorts\/)([\w-]{11})/)?.[1]; if (yt) { q = `site:youtube.com "${yt}"`; g = yt }
  return { u: l.u, tim: 'https://www.google.com/search?hl=vi&q=' + encodeURIComponent(q), khop: g, path: `projects/${ID}/idx/${l.k}`, ...(l.ver ? { ifVersion: l.ver } : {}) } });
console.log(JSON.stringify({ tong: all.size, toi_luot: gan.length, con_lai: gan.length - lay.length, link: lay }, null, 1));
