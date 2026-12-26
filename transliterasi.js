/*!
 * Alih aksara Kawi: mesin alih aksara Latin ⇄ aksara Kawi
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/kawi
 */
// Alih aksara Latin ⇄ aksara Kawi (Unicode blok Kawi, U+11F00–U+11F5F).
// Ejaan Latin mengikuti alih aksara ilmiah Jawa Kuno (ā ī ū ṛ ṅ ñ ṭ ḍ ṇ ś ṣ ĕ), dengan ketikan mudah:
//   aa ii uu → ā ī ū · ng → ṅ · ny → ñ · sh → ś · .t .d .n .s .r .l .m .h → ṭ ḍ ṇ ṣ ṛ ḷ ṁ ḥ · ə, ë → ĕ (pĕpĕt)
// e (juga é, ê) = taling, ĕ = pĕpĕt, o (juga ô) = taling tarung.
// Ejaan sehari-hari (aturEjaan('sehari') atau opsi { ejaan: 'sehari' }): e = pĕpĕt dan é/è/ê = taling,
// seperti ejaan bahasa Indonesia dan Jawa modern; sy = ś. Bawaannya ejaan ilmiah.
// Gugus konsonan memakai pasangan (conjoiner U+11F42) atau pangkon yang tampak (killer U+11F41).
// Vokal di awal kata atau sesudah vokal lain ditulis dengan aksara swara.
(function (root) {
  const K = n => String.fromCodePoint(n);
  const CONJOINER = K(0x11F42), KILLER = K(0x11F41), REPHA = K(0x11F02);
  const ANUSVARA = K(0x11F01), VISARGA = K(0x11F03), CANDRABINDU = K(0x11F00);
  const DANDA = K(0x11F43), DANDA2 = K(0x11F44);

  // Aksara wyañjana (konsonan), urutan Sanskerta
  const WYANJANA = {
    k: 0x11F12, kh: 0x11F13, g: 0x11F14, gh: 0x11F15, 'ṅ': 0x11F16,
    c: 0x11F17, ch: 0x11F18, j: 0x11F19, jh: 0x11F1A, 'ñ': 0x11F1B,
    'ṭ': 0x11F1C, 'ṭh': 0x11F1D, 'ḍ': 0x11F1E, 'ḍh': 0x11F1F, 'ṇ': 0x11F20,
    t: 0x11F21, th: 0x11F22, d: 0x11F23, dh: 0x11F24, n: 0x11F25,
    p: 0x11F26, ph: 0x11F27, b: 0x11F28, bh: 0x11F29, m: 0x11F2A,
    y: 0x11F2B, r: 0x11F2C, l: 0x11F2D, w: 0x11F2E,
    'ś': 0x11F2F, 'ṣ': 0x11F30, s: 0x11F31, h: 0x11F32, 'jñ': 0x11F33
  };
  for (const k in WYANJANA) WYANJANA[k] = K(WYANJANA[k]);

  // Aksara swara (vokal mandiri) dan sandhangan vokal
  const SWARA = {
    a: K(0x11F04), 'ā': K(0x11F05), i: K(0x11F06), 'ī': K(0x11F07), u: K(0x11F08), 'ū': K(0x11F09),
    'ṛ': K(0x11F0A), 'ṝ': K(0x11F0B), 'ḷ': K(0x11F0C), 'ḹ': K(0x11F0D),
    e: K(0x11F0E), ai: K(0x11F0F), o: K(0x11F10), 'ĕ': K(0x11F04) + K(0x11F40)
  };
  const VOKAL = {
    a: '', 'ā': K(0x11F34), i: K(0x11F36), 'ī': K(0x11F37), u: K(0x11F38), 'ū': K(0x11F39),
    'ṛ': K(0x11F3A), 'ṝ': K(0x11F3A) + K(0x11F34), 'ḷ': null, 'ḹ': null,
    e: K(0x11F3E), ai: K(0x11F3F), o: K(0x11F3E) + K(0x11F34), 'ĕ': K(0x11F40)
  };
  const NAMA_VOKAL = {
    'ā': 'tarung (ā)', i: 'wulu (i)', 'ī': 'wulu dirgha (ī)', u: 'suku (u)', 'ū': 'suku dirgha (ū)',
    'ṛ': 'ṛ', 'ṝ': 'ṝ', e: 'taling (e)', ai: 'dirgha mure (ai)', o: 'taling tarung (o)', 'ĕ': 'pĕpĕt (ĕ)'
  };
  const ANGKA = [...Array(10)].map((_, i) => K(0x11F50 + i));

  const TOKEN = /jñ|kh|gh|ch|jh|ṭh|ḍh|th|dh|ph|bh|ai|[aāiīuūṛṝḷḹeoĕ]|[kgṅcjñṭḍṇtdnpbmyrlwśṣsh]|[0-9]+|[\s\S]/g;

  const EJAAN = { ilmiah: 'Ilmiah', sehari: 'Sehari-hari' };
  let ejaanAktif = 'ilmiah';
  const aturEjaan = e => { if (EJAAN[e]) ejaanAktif = e; return ejaanAktif; };
  const pilihEjaan = e => (EJAAN[e] ? e : ejaanAktif);

  function siapkan(teks, ejaan) {
    let t = teks.normalize('NFC').toLowerCase().replace(/(?<=^|[\s\p{L}'])\.e/gu, 'é');
    if (pilihEjaan(ejaan) === 'sehari') t = t.replace(/e/g, 'ĕ').replace(/sy/g, 'ś');
    return t
      .replace(/[əë]/g, 'ĕ').replace(/[éèêē]/g, 'e').replace(/[ôō]/g, 'o')
      .replace(/(?<=^|[\s\p{L}'])\.([tdnsrlmh])/gu, (m, b) => ({ t: 'ṭ', d: 'ḍ', n: 'ṇ', s: 'ṣ', r: 'ṛ', l: 'ḷ', m: 'ṁ', h: 'ḥ' })[b])
      .replace(/[mṁṃ]\u0310/g, '\u0310')     // m̐ = candrabindu (ardhacandra), diwakili U+0310 sampai dianalisis
      .replace(/ṃ/g, 'ṁ').replace(/ṙ/g, 'ṛ')
      .replace(/aa/g, 'ā').replace(/ii/g, 'ī').replace(/uu/g, 'ū').replace(/ṛṛ/g, 'ṝ')
      .replace(/ng/g, 'ṅ').replace(/ny/g, 'ñ').replace(/sh/g, 'ś')
      .replace(/x/g, 'ks').replace(/v/g, 'w').replace(/f/g, 'p').replace(/z/g, 'j').replace(/q/g, 'k');
  }

  // Ketikan mudah → huruf berdiakritik untuk ditampilkan (besar-kecil huruf dipertahankan)
  function latinRapi(teks) {
    const besar = (m, r) => (m[0] !== m[0].toLowerCase() ? r.toUpperCase() : r);
    return teks.normalize('NFC')
      .replace(/(?<=^|[\s\p{L}'])\.([tdnsrlmhTDNSRLMH])/gu, (m, b) => besar(b, { t: 'ṭ', d: 'ḍ', n: 'ṇ', s: 'ṣ', r: 'ṛ', l: 'ḷ', m: 'ṁ', h: 'ḥ' }[b.toLowerCase()]))
      .replace(/(?<=^|[\s\p{L}'])\.([eE])/gu, (m, b) => (b === 'E' ? 'É' : 'é'))
      .replace(/n'y/gi, m => m.replace("'", ''))
      .replace(/aa|ii|uu/gi, m => besar(m, { aa: 'ā', ii: 'ī', uu: 'ū' }[m.toLowerCase()]))
      .replace(/[{}\u{11F45}-\u{11F4F}]/gu, '').replace(/ {2,}/g, ' ');   // kurung pilin dan tanda hiasan tidak punya bacaan Latin
  }
  const namaKons = x => `${x}a`;

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  // pasangan: true = gugus konsonan memakai pasangan, false = pangkon
  // spasi: false = tulisan tradisional tanpa spasi (scriptio continua); konsonan akhir kata menyatu
  // dengan kata berikutnya: tan ana → 𑼡𑼥𑼥, pasangan dan layar ikut menyambung antarkata
  function analisisInti(teks, { pasangan = true, spasi = true, ejaan } = {}) {
    let t = siapkan(teks, ejaan).match(TOKEN) || [];
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === '\u00A0' || x === '-'));
    const sambung = pasangan ? CONJOINER : KILLER;
    const seg = [];
    let cur = null, mati = false, sesudahVokal = false, putus = false, repha = false;
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };
    const tambah = (a, l, k) => { cur.a += a; cur.l += l; if (k) cur.k.push(k); };
    const isVokal = x => x in VOKAL;
    const isKons = x => x in WYANJANA;

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];

      if (isVokal(x)) {
        if (mati && VOKAL[x] !== null) tambah(VOKAL[x], x, x === 'a' ? '' : NAMA_VOKAL[x]);
        else {
          if (mati) tambah(KILLER, '', 'pangkon');
          baru(SWARA[x], x, `aksara swara ${x}`);                          // ādi → 𑼅𑼣𑼶
        }
        mati = false; sesudahVokal = true; putus = false;
        continue;
      }

      if (x === '\u0310') {                                              // candrabindu
        if (cur && !mati) tambah(CANDRABINDU, 'm\u0310', 'ardhacandra (m\u0310)');
        else seg.push({ a: CANDRABINDU, l: 'm\u0310', k: ['ardhacandra'] });
        sesudahVokal = false;
        continue;
      }
      if (x === 'ṁ' || x === 'ḥ') {                                       // anusvara (cĕcak), visarga (wignyan)
        if (cur && !mati) tambah(x === 'ṁ' ? ANUSVARA : VISARGA, x, x === 'ṁ' ? 'cĕcak (ṁ)' : 'wignyan (ḥ)');
        else seg.push({ a: x === 'ṁ' ? ANUSVARA : VISARGA, l: x, k: [x === 'ṁ' ? 'cĕcak' : 'wignyan'] });
        sesudahVokal = false;
        continue;
      }

      if (isKons(x)) {
        const lanjutVokal = isVokal(lanjut);
        if (repha) {                                                       // karma → ka + (repha) ma
          baru(REPHA + WYANJANA[x], 'r' + x, `layar (r), lalu ${namaKons(x)}`);
          repha = false;
        } else if (mati) {
          tambah(sambung + WYANJANA[x], x, pasangan ? `pasangan ${namaKons(x)}` : `pangkon, lalu ${namaKons(x)}`);
        } else if (sesudahVokal && !lanjutVokal && !putus && (x === 'ṅ' || x === 'h')) {
          tambah(x === 'ṅ' ? ANUSVARA : VISARGA, x, x === 'ṅ' ? 'cĕcak (ṅ)' : 'wignyan (h)');   // raṅ, tuhan? (h hanya di akhir suku kata)
          sesudahVokal = false; putus = false;
          continue;
        } else if (sesudahVokal && !lanjutVokal && !putus && x === 'r' && isKons(lanjut)) {
          repha = true; sesudahVokal = false;                              // layar ditaruh di atas konsonan berikutnya
          continue;
        } else {
          baru(WYANJANA[x], x, namaKons(x));
        }
        mati = true; sesudahVokal = false; putus = false;
        continue;
      }

      // Bukan huruf
      if (x === "'" && mati) { putus = true; continue; }
      if (repha) { baru(WYANJANA.r + KILLER, 'r', 'ra + pangkon'); repha = false; }
      if (mati) tambah(KILLER, '', 'pangkon');
      mati = false; sesudahVokal = false; putus = false;
      if (/^[0-9]+$/.test(x)) seg.push({ a: [...x].map(d => ANGKA[d]).join(''), l: x, k: ['angka'] });
      else if (x === ',') seg.push({ a: DANDA, l: x, k: ['carik (danda)'] });
      else if (x === '.') seg.push({ a: DANDA2, l: x, k: ['pasalinan (danda ganda)'] });
      else if (x === '{' || x === '}') seg.push({ a: K(x === '{' ? 0x11F4E : 0x11F4F), l: x, k: [x === '{' ? 'pilin, hiasan pembuka' : 'pilin penutup'] });   // {Swasti} → 𑽎…𑽏
      else if (x !== "'") seg.push({ a: x, l: x, k: [] });
      cur = null;
    }
    if (repha) baru(WYANJANA.r + KILLER, 'r', 'ra + pangkon');
    else if (mati) tambah(KILLER, '', 'pangkon');
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w')
      // ai, au, dan aa di tengah kata dibaca terpisah (kain = ka-in, saat = sa-at), bukan diftong atau a panjang;
      // ai dan au di akhir kata tetap diftong (pantai, pulau)
      .replace(/([aA])(?=[iuIU]\p{L})|([aA])(?=[aA])/gu, (m, a, b) => (a || b) + "'");
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara Kawi → Latin (ejaan ilmiah)
  const BALIK_K = {}, BALIK_S = {}, BALIK_V = {};
  for (const [l, a] of Object.entries(WYANJANA)) BALIK_K[a] = l;
  for (const [l, a] of Object.entries(SWARA)) if ([...a].length === 1) BALIK_S[a] = l;
  const V = { 0x11F34: 'ā', 0x11F35: 'ā', 0x11F36: 'i', 0x11F37: 'ī', 0x11F38: 'u', 0x11F39: 'ū', 0x11F3A: 'ṛ', 0x11F3E: 'e', 0x11F3F: 'ai', 0x11F40: 'ĕ' };
  for (const c in V) BALIK_V[K(+c)] = V[c];

  function balik(teks, { ejaan } = {}) {
    const hasil = balikIlmiah(teks);
    // Ejaan sehari-hari: pĕpĕt ditulis e, taling ditulis é
    return pilihEjaan(ejaan) === 'sehari' ? hasil.replace(/ĕ/g, '\u0000').replace(/e/g, 'é').replace(/E/g, 'É').replace(/\u0000/g, 'e') : hasil;
  }
  function balikIlmiah(teks) {
    const cs = [...teks.normalize('NFC')];
    let out = '', i = 0;
    while (i < cs.length) {
      const c = cs[i];
      if (c === REPHA) { out += 'r'; i++; continue; }
      if (c in BALIK_K) {
        out += BALIK_K[c]; i++;
        // pasangan berturut-turut
        while (cs[i] === CONJOINER && cs[i + 1] in BALIK_K) { out += BALIK_K[cs[i + 1]]; i += 2; }
        let v = 'a';
        if (cs[i] === KILLER) { v = ''; i++; }
        else if (cs[i] === K(0x11F3E) && (cs[i + 1] === K(0x11F34) || cs[i + 1] === K(0x11F35))) { v = 'o'; i += 2; }
        else if (cs[i] in BALIK_V) { v = BALIK_V[cs[i]]; i++; }
        out += v;
        continue;
      }
      if (c === K(0x11F04) && cs[i + 1] === K(0x11F40)) { out += 'ĕ'; i += 2; continue; }
      if (c in BALIK_S) { out += BALIK_S[c]; i++; continue; }
      if (c === ANUSVARA) { out += 'ṅ'; i++; continue; }
      if (c === CANDRABINDU) { out += 'm\u0310'; i++; continue; }
      if (c === VISARGA) { out += 'h'; i++; continue; }
      if (c === DANDA) { out += ','; i++; continue; }
      if (c === DANDA2) { out += '.'; i++; continue; }
      const cp = c.codePointAt(0);
      if (cp >= 0x11F50 && cp <= 0x11F59) { out += String(cp - 0x11F50); i++; continue; }
      if (cp >= 0x11F45 && cp <= 0x11F4F) { i++; continue; }          // tanda baca hiasan
      if (c === KILLER || c === CONJOINER) { i++; continue; }
      out += c; i++;
    }
    // Huruf besar di awal kalimat
    return out.replace(/(^|[.!?]\s+)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Kawi',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/kawi',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraKawi = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, siapkan, latinRapi, aturEjaan, EJAAN,
    get ejaan() { return ejaanAktif; }, WYANJANA, SWARA, VOKAL, ANUSVARA, VISARGA, REPHA, KILLER, CONJOINER, ANGKA, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraKawi;
})(typeof window !== 'undefined' ? window : globalThis);
