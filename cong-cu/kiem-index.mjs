// Chọn link tới lượt tra index trên Google. Chỉ đọc file, không ghi gì.
// Dùng: node kiem-index.mjs toi-luot projects.txt [mã dự án]             dự án nào tới lượt tra, có mã thì chỉ xét dự án đó
//       node kiem-index.mjs <mã dự án> projects.txt posts.txt channels.txt idx.txt [số link tối đa, mặc định 20]
//       thêm chữ chi-bam ở cuối: chỉ in các link chủ dự án chọn trong hộp Check Google (gq.us), tối đa 100
// Bốn file là kết quả db_list lưu ra file (as_file) của projects và posts, channels, idx của đúng dự án đó. Chưa có idx thì ghi "-".
import fs from 'fs';
const doc = f => f === '-' || !f ? [] : fs.readFileSync(f, 'utf8').split('\n').map(x => x.trim()).filter(x => x.startsWith('{')).map(x => { try { return JSON.parse(x) } catch { return {} } }).filter(x => x.id && x.data);
const [ID, ...fs0] = process.argv.slice(2), [pj, ps, cs, ix] = (ID === 'toi-luot' ? fs0.slice(0, 1) : fs0.slice(0, 4)).map(doc), BAM = fs0.includes('chi-bam'), TOI_DA = Math.max(0, Math.min(BAM ? 100 : 20, +(fs0[4] ?? 20) || 0));
// phiên trực đang check các link này (gq.dang trong vòng 45 phút) thì lịch tra để yên
const dangCheck = J => !!J.gq?.dang && Date.now() - new Date(J.gq.dang) < 27e5;
// cách tự tra Google của dự án, chọn trong Cài đặt của tab Gửi index; phải giống hàm gkM trong app
const co = (v, L, m) => L.includes(+v) && v !== null && v !== '' ? +v : m;
const cai = J => { const g = J.gtr || {}, k = Array.isArray(g.k) ? g.k.filter(x => ['c', 'x', 'w'].includes(x)) : [];
  return { d: co(g.d, [0, 7, 14, 30], 7), k: k.length ? k : ['c', 'x', 'w'], l: ['sent', 'no', 'wait'].includes(g.l) ? g.l : 'all', a: co(g.a, [30, 90, 180], 0), n: co(g.n, [20, 50, 100, 200], 0) } };
if (ID === 'toi-luot' && pj) {
  // có link bạn bấm Tra trên Google thì tới lượt ngay; lượt tuần: dự án có lịch tra riêng (gil) thì lượt nào của lịch cũng tra;
  // đi chung lịch đăng thì chờ từ 10 giờ, trừ khi lịch chỉ chạy trước 10 giờ. Phải giống hàm gN trong app
  const d = new Date(), p2 = n => String(n).padStart(2, '0'), nay = `${d.getFullYear()}-${p2(d.getMonth() + 1)}-${p2(d.getDate())}`, goc = pj.find(x => x.data.root)?.data;
  const gio = J => { if (J.gil?.h?.length) return true; const h = (goc || J).gio?.h || (goc ? ['09:30', '15:30'] : []); return d.getHours() >= 10 || (h.length > 0 && h.every(x => x < '10:00')) };
  const L = pj.filter(x => !fs0[1] || x.id === fs0[1]).map(({ id, data: J }) => ({ ma: id, ten: J.name, tuan: cai(J).d > 0 && (!J.idxNext || J.idxNext <= nay) && gio(J), bam: dangCheck(J) ? 0 : J.gq?.us?.length || 0, han: J.idxNext || '' })).filter(x => x.tuan || x.bam);
  L.sort((a, b) => !!b.bam - !!a.bam || (a.han < b.han ? -1 : a.han > b.han ? 1 : 0));
  console.log(JSON.stringify({ toi_luot: L }, null, 1)); process.exit(0);
}
if (!pj || !ps || !cs) { console.error('Dùng: node kiem-index.mjs <mã dự án> projects.txt posts.txt channels.txt idx.txt'); process.exit(1) }
const J = pj.find(x => x.id === ID)?.data; if (!J) { console.error('Không thấy dự án ' + ID); process.exit(1) }
// phải giống hàm hk trong app
export const hk = u => { let a = 5381, b = 52711; for (let i = 0; i < u.length; i++) { const c = u.charCodeAt(i); a = (a * 33 ^ c) >>> 0; b = (b * 31 + c) >>> 0 } return 'l' + a.toString(36) + b.toString(36) };
const ok = u => /^https?:\/\/\S+$/.test(u || ''), NGAY = 864e5, C = cai(J), TUAN = (C.d || 7) - 1, now = Date.now(), cach = d => d ? (now - new Date(d)) / NGAY : 1e9;
// ngày gửi index: bạn đánh dấu trong app hoặc Sinbyte ghi nhận, lấy cái mới hơn
const all = new Map(), them = (k0, u, gui, dang) => { if (!ok(u) || all.has(u)) return; const x = gui?.u === u && gui.at || '', d = J.sbr?.m?.[hk(u)]?.d || ''; all.set(u, { k0, u, gui: x > d ? x : d, dang }) };
ps.filter(p => p.data.status === 'posted').sort((a, b) => (b.data.date || '').localeCompare(a.data.date || '')).forEach(p => them(p.data.kind === 'share' ? 'w' : 'x', p.data.url, p.data.idx, p.data.date || ''));
cs.filter(c => !c.data.off).forEach(c => { const u = J.links?.[c.id]?.url || c.data.url; them('c', u, c.data.idx, '') });
const kq = Object.fromEntries((ix || []).map(x => [x.id, x])), yc = new Set(!BAM && dangCheck(J) ? [] : J.gq?.us || []);
// kết quả Sinbyte của nhóm link có từ lúc nào, giống sbT trong app
const sbT = k => { const A = J.sbr?.at || '', q = J.sbq || {}; return !A || !q.ks || (A > (q.at || '') && q.ks.includes(k)) ? A : q.t?.[k] || '' };
const p2 = n => String(n).padStart(2, '0'), td = new Date(); td.setDate(td.getDate() - C.a);
const tu = C.a ? `${td.getFullYear()}-${p2(td.getMonth() + 1)}-${p2(td.getDate())}` : '';
const trong = l => { const k = hk(l.u), g = kq[k]?.data, s = J.sbr?.m?.[k]?.s, t = sbT(l.k0) || J.sbr?.at || '', yes = (g && (!s || g.at > t) ? g.s : s) === 'yes';
  return C.d > 0 && C.k.includes(l.k0) && (!tu || l.k0 === 'c' || l.dang >= tu) && (!['sent', 'wait'].includes(C.l) || !!l.gui) && (!['no', 'wait'].includes(C.l) || !yes) };
let xong = 0; // link đã tra trong đợt này, để không vượt số link tối đa mỗi đợt
const gan = [...all.values()].map(l => { const k = hk(l.u), r = kq[k]?.data, tra = r?.at ? cach(r.at) : 1e9; let uu = 9;
  if (yc.has(l.u)) uu = 0;                                               // bạn bấm Tra index
  else if (r?.s !== 'yes' && l.gui && cach(l.gui) >= 3 && tra >= TUAN) uu = 1; // đã gửi index từ 3 ngày
  else if (!r) uu = 2;                                                   // chưa tra lần nào
  else if (r?.s === 'no' && tra >= TUAN) uu = 3;
  else if (r?.s === 'yes' && tra >= TUAN) uu = 4;                        // xem còn trên Google không
  if (r && tra < TUAN && (C.k.includes(l.k0))) xong++;
  if (uu && (BAM || !trong(l))) uu = 9; // theo cài đặt của dự án
  return { ...l, k, tra, uu, ver: kq[k]?.version } }).filter(l => l.uu < 9).sort((a, b) => !!a.uu - !!b.uu || (C.n ? 0 : a.uu - b.uu) || b.tra - a.tra || a.uu - b.uu);
if (C.n && !BAM) { const bam = gan.filter(l => !l.uu).length; gan.length = Math.min(gan.length, bam + Math.max(0, C.n - xong)) } // có giới hạn thì link lâu chưa tra nhất đi trước
const lay = gan.slice(0, TOI_DA).map(l => { let g = l.u.replace(/^https?:\/\/(www\.|m\.)?/, '').replace(/[?#].*$/, '').replace(/\/$/, ''), q = 'site:' + g;
  const yt = l.u.match(/(?:youtu\.be\/|[?&]v=|\/shorts\/)([\w-]{11})/)?.[1]; if (yt) { q = `site:youtube.com "${yt}"`; g = yt }
  return { u: l.u, tim: 'https://www.google.com/search?hl=vi&q=' + encodeURIComponent(q), khop: g, path: (J.root ? '' : `projects/${ID}/`) + 'idx/' + l.k, ...(l.ver ? { ifVersion: l.ver } : {}) } });
console.log(JSON.stringify({ tong: all.size, toi_luot: gan.length, con_lai: gan.length - lay.length, chu_ky: C.d || 7, link: lay }, null, 1));
