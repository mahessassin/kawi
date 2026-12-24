# Motif khas tiap aksara untuk pola latar editor gambar dan latar bagian Huruf.
# Halaman Kawi, Bali, Batak, dan Rejang dibangun dari halaman Jawa; berkas ini mengganti motif Jawa
# (Keris, Parang, Kawung, Truntum) dengan motif daerahnya. Salinan yang sama ada di repo Kawi, Bali, Batak, dan Rejang.
import re
from urllib.parse import quote

ULANG = "  // Gambar di sembilan posisi agar ubin bersambung tanpa jahitan\n  const ulang = (x, w, h, f) => { for (const dx of [-w, 0, w]) for (const dy of [-h, 0, h]) { x.save(); x.translate(dx, dy); f(); x.restore(); } };\n"

MOTIF = {
    'kawi': {
        'tombol': [('surya', 'Surya Majapahit'), ('padma', 'Padma'), ('sulur', 'Sulur'), ('tumpal', 'Tumpal')],
        'op': {'surya': 14, 'padma': 14, 'sulur': 14, 'tumpal': 12},
        'css': "<g fill='none' stroke='{c}' stroke-opacity='.07' stroke-width='1'><circle cx='24' cy='24' r='3'/>"
               "<path d='M24 12v7M24 29v7M12 24h7M29 24h7M15.5 15.5l5 5M27.5 27.5l5 5M32.5 15.5l-5 5M20.5 27.5l-5 5'/></g>",
        'js': r'''    } else if (jenis === 'surya') {
      // Surya Majapahit: matahari bersudut delapan dengan sinar panjang dan pendek berselang
      const t = Math.round(120 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.5 * sk); x.lineJoin = 'round';
      const surya = (cx, cy, r) => ulang(x, t, t, () => {
        x.beginPath();
        for (let i = 0; i < 32; i++) { const a = i * Math.PI / 16, rr = i % 2 ? r * .42 : i % 4 === 0 ? r : r * .7; x.lineTo(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr); }
        x.closePath(); x.stroke();
        x.beginPath(); x.arc(cx, cy, r * .26, 0, Math.PI * 2); x.fill();
      });
      surya(t * .25, t * .25, t * .2); surya(t * .75, t * .75, t * .2);
    } else if (jenis === 'padma') {
      // Padma: bunga teratai seperti pada relief candi
      const t = Math.round(100 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.5 * sk); x.lineJoin = 'round';
      const kelopak = (w, h, miring) => { x.save(); x.rotate(miring); x.beginPath(); x.moveTo(0, 0); x.bezierCurveTo(w, -h * .35, w * .5, -h * .8, 0, -h); x.bezierCurveTo(-w * .5, -h * .8, -w, -h * .35, 0, 0); x.stroke(); x.restore(); };
      const padma = (cx, cy, s) => ulang(x, t, t, () => {
        x.save(); x.translate(cx, cy);
        kelopak(s * .3, s * .62, 0);
        kelopak(s * .28, s * .5, -.75); kelopak(s * .28, s * .5, .75);
        kelopak(s * .24, s * .38, -1.35); kelopak(s * .24, s * .38, 1.35);
        x.beginPath(); x.ellipse(0, s * .05, s * .28, s * .06, 0, 0, Math.PI * 2); x.fill();
        x.restore();
      });
      padma(t * .25, t * .42, t * .4); padma(t * .75, t * .92, t * .4);
    } else if (jenis === 'sulur') {
      // Sulur: batang melengkung bergelung, hiasan pinggir candi
      const t = Math.round(120 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.6 * sk); x.lineCap = 'round';
      const gelung = (ox, oy, a0, r, arah) => { x.beginPath(); for (let i = 0; i <= 48; i++) { const a = a0 + arah * i * .2, rr = r * (1 - i / 56); x.lineTo(ox + Math.cos(a) * rr, oy + Math.sin(a) * rr); } x.stroke(); };
      for (const y0 of [t * .25, t * .75]) ulang(x, t, t, () => {
        x.beginPath(); x.moveTo(0, y0);
        x.bezierCurveTo(t * .2, y0 - t * .16, t * .3, y0 - t * .16, t * .5, y0);
        x.bezierCurveTo(t * .7, y0 + t * .16, t * .8, y0 + t * .16, t, y0); x.stroke();
        gelung(t * .25, y0 - t * .2, Math.PI / 2, t * .08, 1); gelung(t * .75, y0 + t * .2, -Math.PI / 2, t * .08, 1);
      });
    } else if (jenis === 'tumpal') {
      // Tumpal: deretan segitiga, hiasan tua Nusantara
      const w = Math.round(60 * sk), h = Math.round(90 * sk); c.width = w; c.height = h; x.lineWidth = Math.max(1, 1.5 * sk); x.lineJoin = 'round';
      x.beginPath(); x.moveTo(w * .06, h * .95); x.lineTo(w * .5, h * .1); x.lineTo(w * .94, h * .95); x.closePath(); x.stroke();
      x.beginPath(); x.moveTo(w * .3, h * .95); x.lineTo(w * .5, h * .52); x.lineTo(w * .7, h * .95); x.closePath(); x.fill();
      x.beginPath(); x.moveTo(w * .5, h * .1); x.lineTo(w * .5, h * .44); x.stroke();
''',
    },
    'bali': {
        'tombol': [('poleng', 'Poleng'), ('gringsing', 'Geringsing'), ('punggel', 'Patra punggel'), ('sari', 'Patra sari')],
        'op': {'poleng': 8, 'gringsing': 14, 'punggel': 16, 'sari': 14},
        'css': "<g fill='none' stroke='{c}' stroke-opacity='.07' stroke-width='1'><path d='M24 6L42 24 24 42 6 24Z'/><path d='M24 16L32 24 24 32 16 24Z'/></g>",
        'js': r'''    } else if (jenis === 'poleng') {
      // Poleng: kotak hitam-putih kain poleng, lambang rwa bhineda
      const t = Math.round(56 * sk); c.width = t; c.height = t;
      x.fillRect(0, 0, t / 2, t / 2); x.fillRect(t / 2, t / 2, t / 2, t / 2);
    } else if (jenis === 'gringsing') {
      // Geringsing: ketupat bersusun seperti kain ikat ganda Tenganan
      const t = Math.round(72 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.5 * sk); x.lineJoin = 'round';
      const wajik = (cx, cy, r, isi) => { x.beginPath(); x.moveTo(cx, cy - r); x.lineTo(cx + r, cy); x.lineTo(cx, cy + r); x.lineTo(cx - r, cy); x.closePath(); isi ? x.fill() : x.stroke(); };
      ulang(x, t, t, () => { for (const [cx, cy] of [[t / 2, t / 2], [0, 0]]) { wajik(cx, cy, t * .46, false); wajik(cx, cy, t * .27, false); wajik(cx, cy, t * .09, true); } });
    } else if (jenis === 'punggel') {
      // Patra punggel: pucuk pakis yang melengkung dan bergelung
      const t = Math.round(110 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.6 * sk); x.lineCap = 'round';
      const punggel = (cx, cy, r, balik) => ulang(x, t, t, () => {
        x.save(); x.translate(cx, cy); if (balik) x.scale(-1, 1);
        x.beginPath(); for (let i = 0; i <= 60; i++) { const a = Math.PI + i * .16, rr = r * (1 - i / 70); x.lineTo(r + Math.cos(a) * rr, Math.sin(a) * rr); } x.stroke();
        x.beginPath(); x.moveTo(0, 0); x.bezierCurveTo(-r * .2, r * 1.2, r * 1.2, r * 1.6, r * 1.9, r * 1.1); x.stroke();
        x.beginPath(); x.moveTo(r * .15, r * .7); x.quadraticCurveTo(r * .9, r * .6, r * 1.1, r * .15); x.stroke();
        x.restore();
      });
      punggel(t * .18, t * .2, t * .15, false); punggel(t * .82, t * .68, t * .15, true);
    } else if (jenis === 'sari') {
      // Patra sari: bunga bermahkota empat dengan putik dan titik sari
      const t = Math.round(90 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.4 * sk);
      const bunga = (cx, cy, r) => ulang(x, t, t, () => {
        for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2 + Math.PI / 4; x.beginPath(); x.ellipse(cx + Math.cos(a) * r * .55, cy + Math.sin(a) * r * .55, r * .5, r * .26, a, 0, Math.PI * 2); x.stroke(); }
        x.beginPath(); x.arc(cx, cy, r * .2, 0, Math.PI * 2); x.fill();
        for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2; x.beginPath(); x.arc(cx + Math.cos(a) * r * 1.05, cy + Math.sin(a) * r * 1.05, r * .08, 0, Math.PI * 2); x.fill(); }
      });
      bunga(t * .25, t * .25, t * .17); bunga(t * .75, t * .75, t * .17);
''',
    },
    'batak': {
        'tombol': [('gorga', 'Gorga'), ('ipon', 'Ipon-ipon'), ('ulos', 'Ulos'), ('desa', 'Desa na ualu')],
        'op': {'gorga': 16, 'ipon': 12, 'ulos': 12, 'desa': 14},
        'css': "<g fill='none' stroke='{c}' stroke-opacity='.07' stroke-width='1'><path d='M0 10L6 4 12 10 18 4 24 10 30 4 36 10 42 4 48 10'/>"
               "<path d='M14 30a5 5 0 1 1 10 0a5 5 0 1 0 10 0'/></g>",
        'js': r'''    } else if (jenis === 'gorga') {
      // Gorga simeol-meol: sulur berpilin berbentuk S, ukiran rumah adat Batak
      const t = Math.round(110 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 2 * sk); x.lineCap = 'round';
      const pilin = (ox, oy, a0, r) => { x.beginPath(); for (let i = 0; i <= 56; i++) { const a = a0 - i * .2, rr = r * (1 - i / 64); x.lineTo(ox + Math.cos(a) * rr, oy + Math.sin(a) * rr); } x.stroke(); };
      const es = (cx, cy, r, putar) => ulang(x, t, t, () => { x.save(); x.translate(cx, cy); x.rotate(putar); pilin(-r, 0, 0, r); pilin(r, 0, Math.PI, r); x.restore(); });
      es(t * .25, t * .28, t * .11, 0); es(t * .75, t * .78, t * .11, Math.PI / 2);
    } else if (jenis === 'ipon') {
      // Ipon-ipon: gigi segitiga berderet, pinggiran gorga
      const w = Math.round(32 * sk), h = Math.round(64 * sk); c.width = w; c.height = h; x.lineWidth = Math.max(1, 1.4 * sk); x.lineJoin = 'round';
      x.beginPath(); x.moveTo(0, h * .05); x.lineTo(w / 2, h * .38); x.lineTo(w, h * .05); x.closePath(); x.fill();
      x.beginPath(); x.moveTo(0, h * .47); x.lineTo(w, h * .47); x.stroke();
      x.beginPath(); x.moveTo(0, h * .92); x.lineTo(w / 2, h * .58); x.lineTo(w, h * .92); x.stroke();
    } else if (jenis === 'ulos') {
      // Ulos ragi hotang: garis tenun dengan deretan ketupat kecil
      const w = Math.round(64 * sk), h = Math.round(32 * sk), g = Math.max(1, 1.2 * sk); c.width = w; c.height = h; x.lineWidth = g;
      for (const f of [.06, .14, .86, .94]) { x.beginPath(); x.moveTo(w * f, 0); x.lineTo(w * f, h); x.stroke(); }
      x.fillRect(w * .3, 0, g * 2, h); x.fillRect(w * .7 - g * 2, 0, g * 2, h);
      x.beginPath(); x.moveTo(w * .5, h * .1); x.lineTo(w * .6, h * .5); x.lineTo(w * .5, h * .9); x.lineTo(w * .4, h * .5); x.closePath(); x.fill();
    } else if (jenis === 'desa') {
      // Desa na ualu: bintang delapan arah mata angin dalam kepercayaan Batak
      const t = Math.round(96 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.5 * sk); x.lineJoin = 'round';
      const bintang = (cx, cy, r) => ulang(x, t, t, () => {
        for (const p of [0, Math.PI / 4]) { x.beginPath(); for (let i = 0; i < 4; i++) { const a = p + i * Math.PI / 2; x.lineTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r); } x.closePath(); x.stroke(); }
        x.beginPath(); x.arc(cx, cy, r * .22, 0, Math.PI * 2); x.fill();
      });
      bintang(t * .25, t * .25, t * .17); bintang(t * .75, t * .75, t * .17);
''',
    },
    'rejang': {
        'tombol': [('rafflesia', 'Rafflesia'), ('paku', 'Relung paku'), ('rebung', 'Pucuk rebung'), ('bambu', 'Bambu')],
        'op': {'rafflesia': 14, 'paku': 16, 'rebung': 12, 'bambu': 12},
        'css': "<g fill='none' stroke='{c}' stroke-opacity='.07' stroke-width='1'><circle cx='24' cy='24' r='3'/>"
               "<circle cx='24' cy='15' r='5'/><circle cx='32.6' cy='21.2' r='5'/><circle cx='29.3' cy='31.3' r='5'/><circle cx='18.7' cy='31.3' r='5'/><circle cx='15.4' cy='21.2' r='5'/></g>",
        'js': r'''    } else if (jenis === 'rafflesia') {
      // Rafflesia arnoldii: bunga lima kelopak berbintik, lambang Bengkulu
      const t = Math.round(130 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.5 * sk);
      const bunga = (cx, cy, r) => ulang(x, t, t, () => {
        for (let i = 0; i < 5; i++) {
          x.save(); x.translate(cx, cy); x.rotate(-Math.PI / 2 + i * 2 * Math.PI / 5);
          x.beginPath(); x.ellipse(r * .62, 0, r * .42, r * .36, 0, 0, Math.PI * 2); x.stroke();
          for (const [px, py] of [[.55, -.12], [.72, .1], [.84, -.08], [.6, .17]]) { x.beginPath(); x.arc(px * r, py * r, r * .05, 0, Math.PI * 2); x.fill(); }
          x.restore();
        }
        x.beginPath(); x.arc(cx, cy, r * .26, 0, Math.PI * 2); x.stroke();
        x.beginPath(); x.arc(cx, cy, r * .14, 0, Math.PI * 2); x.fill();
      });
      bunga(t * .27, t * .27, t * .2); bunga(t * .77, t * .77, t * .2);
    } else if (jenis === 'paku') {
      // Relung paku: pucuk pakis bergelung, motif batik besurek Bengkulu
      const t = Math.round(110 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.6 * sk); x.lineCap = 'round';
      const paku = (cx, cy, r, balik) => ulang(x, t, t, () => {
        x.save(); x.translate(cx, cy); if (balik) x.scale(-1, 1);
        const q = f => [(1 - f) ** 2 * -.2 * r + 2 * f * (1 - f) * -1.2 * r, (1 - f) ** 2 * 2 * r + 2 * f * (1 - f) * .6 * r];
        x.beginPath(); x.moveTo(-r * .2, r * 2); x.quadraticCurveTo(-r * 1.2, r * .6, 0, 0); x.stroke();
        x.beginPath(); for (let i = 0; i <= 56; i++) { const a = Math.PI + i * .17, rr = r * .7 * (1 - i / 64); x.lineTo(r * .7 + Math.cos(a) * rr, Math.sin(a) * rr); } x.stroke();
        for (const f of [.22, .42, .62]) { const [px, py] = q(f); x.beginPath(); x.ellipse(px - r * .3, py, r * .28, r * .1, -.5, 0, Math.PI * 2); x.stroke(); x.beginPath(); x.ellipse(px + r * .3, py, r * .28, r * .1, .5, 0, Math.PI * 2); x.stroke(); }
        x.restore();
      });
      paku(t * .3, t * .12, t * .14, false); paku(t * .76, t * .6, t * .14, true);
    } else if (jenis === 'rebung') {
      // Pucuk rebung: tunas bambu berbentuk segitiga, motif tenun dan ukiran Melayu
      const w = Math.round(56 * sk), h = Math.round(100 * sk); c.width = w; c.height = h; x.lineWidth = Math.max(1, 1.4 * sk); x.lineJoin = 'round';
      x.beginPath(); x.moveTo(w * .08, h * .96); x.lineTo(w * .5, h * .06); x.lineTo(w * .92, h * .96); x.closePath(); x.stroke();
      for (const f of [.32, .52, .72]) { const y = h * f, d = (f - .06) / .9 * w * .42 * .8; x.beginPath(); x.moveTo(w * .5 - d, y + h * .12); x.lineTo(w * .5, y); x.lineTo(w * .5 + d, y + h * .12); x.stroke(); }
      x.beginPath(); x.arc(w * .5, h * .9, w * .05, 0, Math.PI * 2); x.fill();
    } else if (jenis === 'bambu') {
      // Bambu: batang beruas dan daun runcing, bahan gelumpai tempat menulis aksara Rejang
      const t = Math.round(90 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.4 * sk); x.lineCap = 'round';
      for (const [bx, oy] of [[t * .25, t * .3], [t * .75, t * .8]]) {
        for (const dx of [-t * .06, t * .06]) { x.beginPath(); x.moveTo(bx + dx, 0); x.lineTo(bx + dx, t); x.stroke(); }
        ulang(x, t, t, () => {
          x.beginPath(); x.moveTo(bx - t * .08, oy); x.lineTo(bx + t * .08, oy); x.stroke();
          x.beginPath(); x.moveTo(bx - t * .06, oy + t * .03); x.lineTo(bx + t * .06, oy + t * .03); x.stroke();
          x.beginPath(); x.ellipse(bx + t * .19, oy - t * .06, t * .13, t * .03, -.45, 0, Math.PI * 2); x.fill();
          x.beginPath(); x.ellipse(bx - t * .17, oy - t * .1, t * .11, t * .026, .5, 0, Math.PI * 2); x.fill();
        });
      }
''',
    },
    'lontara': {
        'tombol': [('walasuji', 'Walasuji'), ('sabbe', 'Sarung sabbe'), ('pinisi', 'Pinisi'), ('lontar', 'Daun lontar')],
        'op': {'walasuji': 14, 'sabbe': 12, 'pinisi': 16, 'lontar': 14},
        'css': "<g fill='none' stroke='{c}' stroke-opacity='.07' stroke-width='1'><path d='M24 6 L42 24 L24 42 L6 24 Z'/><path d='M24 15 L33 24 L24 33 L15 24 Z'/></g>",
        'js': r'''    } else if (jenis === 'walasuji') {
      // Walasuji: anyaman bambu belah ketupat, lambang sulapa eppa (empat sisi) dalam budaya Bugis-Makassar
      const t = Math.round(80 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.4 * sk); x.lineJoin = 'round';
      const wajik = (cx, cy, r) => { x.beginPath(); x.moveTo(cx, cy - r); x.lineTo(cx + r, cy); x.lineTo(cx, cy + r); x.lineTo(cx - r, cy); x.closePath(); x.stroke(); };
      ulang(x, t, t, () => {
        for (const [cx, cy] of [[t / 2, t / 2], [0, 0]]) {
          wajik(cx, cy, t * .4); wajik(cx, cy, t * .22);
          x.beginPath(); x.arc(cx, cy, t * .045, 0, Math.PI * 2); x.fill();
        }
      });
    } else if (jenis === 'sabbe') {
      // Sarung sabbe: kotak-kotak kecil (balo renni) tenun sutra Bugis
      const t = Math.round(64 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.2 * sk);
      for (const f of [.08, .16, .58]) {
        x.beginPath(); x.moveTo(f * t, 0); x.lineTo(f * t, t); x.stroke();
        x.beginPath(); x.moveTo(0, f * t); x.lineTo(t, f * t); x.stroke();
      }
      x.fillRect(.08 * t, .08 * t, .08 * t, .08 * t);
      for (const [px, py] of [[.37, .37], [.79, .79], [.37, .79], [.79, .37]]) x.fillRect((px - .02) * t, (py - .02) * t, .04 * t, .04 * t);
    } else if (jenis === 'pinisi') {
      // Pinisi: perahu layar Bugis-Makassar dengan dua tiang dan layar bersusun
      const t = Math.round(120 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.4 * sk); x.lineJoin = 'round'; x.lineCap = 'round';
      const kapal = (cx, cy, r) => ulang(x, t, t, () => {
        x.beginPath(); x.moveTo(cx - r, cy - r * .08); x.quadraticCurveTo(cx - r * .7, cy + r * .35, cx, cy + r * .35); x.quadraticCurveTo(cx + r * .75, cy + r * .35, cx + r * 1.15, cy - r * .15); x.closePath(); x.stroke();
        for (const [mx, h] of [[-.3, 1.05], [.3, 1.25]]) {
          x.beginPath(); x.moveTo(cx + mx * r, cy); x.lineTo(cx + mx * r, cy - h * r); x.stroke();
          x.beginPath(); x.moveTo(cx + mx * r, cy - h * r * .92); x.lineTo(cx + mx * r + r * .42, cy - r * .18); x.lineTo(cx + mx * r, cy - r * .18); x.closePath(); x.stroke();
        }
        x.beginPath(); x.moveTo(cx + .3 * r, cy - 1.2 * r); x.lineTo(cx + 1.3 * r, cy - .12 * r); x.stroke();
        x.beginPath(); x.moveTo(cx - r * 1.1, cy + r * .6); x.quadraticCurveTo(cx - r * .8, cy + r * .48, cx - r * .5, cy + r * .6); x.quadraticCurveTo(cx - r * .2, cy + r * .72, cx + r * .1, cy + r * .6); x.stroke();
      });
      kapal(t * .3, t * .42, t * .17); kapal(t * .8, t * .9, t * .17);
    } else if (jenis === 'lontar') {
      // Daun lontar: daun palem berbentuk kipas, bahan naskah lontara
      const t = Math.round(100 * sk); c.width = t; c.height = t; x.lineWidth = Math.max(1, 1.3 * sk); x.lineCap = 'round';
      const kipas = (cx, cy, r) => ulang(x, t, t, () => {
        x.beginPath(); x.moveTo(cx, cy + r * .9); x.lineTo(cx, cy); x.stroke();
        for (let i = 0; i <= 8; i++) { const a = -Math.PI * .9 + i * Math.PI * .1; x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r); x.stroke(); }
        x.beginPath(); x.arc(cx, cy, r, -Math.PI * .9, -Math.PI * .1); x.stroke();
      });
      kipas(t * .28, t * .4, t * .22); kipas(t * .78, t * .9, t * .22);
''',
    },
}


def pasang(s, aksara, tinta):
    """Ganti motif Jawa di halaman hasil bangunan dengan motif aksara ini. tinta: warna garis latar Huruf (#rrggbb)."""
    m = MOTIF[aksara]

    def ganti(pola, baru, flags=0):
        nonlocal s
        s2, n = re.subn(pola, lambda _: baru, s, flags=flags)
        assert n == 1, (n, pola[:80])
        s = s2

    # Tombol pilihan pola
    tombol = ''.join(f'            <button type="button" data-pola="{k}" aria-pressed="false"><i></i>{n}</button>\n' for k, n in m['tombol'])
    ganti(r'            <button type="button" data-pola="keris".*?<i></i>Truntum</button>\n', tombol, re.S)
    # Gambar ubin
    ganti(r"    \} else if \(jenis === 'keris'\) \{.*?(?=    \} else if \(jenis === 'aksara'\) \{)", m['js'], re.S)
    ganti(re.escape("  const SUDUT_POLA = { parang: -45 };\n"), "  const SUDUT_POLA = {};\n" + ULANG)
    ganti(r"  const OP_POLA = \{ keris: 20, parang: 14, kawung: 11, truntum: 14, aksara: 14 \}",
          '  const OP_POLA = { ' + ', '.join(f'{k}: {v}' for k, v in m['op'].items()) + ', aksara: 14 }')
    # Latar bagian Huruf
    svg = "<svg xmlns='http://www.w3.org/2000/svg' width='48' height='48' viewBox='0 0 48 48'>" + m['css'].format(c=tinta) + "</svg>"
    ganti(r' --kawung:url\("data:image/svg\+xml,[^"]*"\)', ' --kawung:url("data:image/svg+xml,' + quote(svg, safe="/:=' .,-") + '")')
    for lama in ("'keris'", "'parang'", "'truntum'", '>Kawung<'):
        assert lama not in s, ('motif Jawa masih ada', lama)
    return s
