# Potongan skrip bersama untuk halaman Kawi: koreksi langsung saat mengetik (ketikan mudah → huruf berdiakritik)
def skrip(pemilih):
    return '''<script>
{
  // Ketikan mudah langsung diganti huruf berdiakritik di kotak tulisan, kursor tetap di tempatnya:
  // aa ii uu → ā ī ū, .t .d .n .s .r .l .m .h → ṭ ḍ ṇ ṣ ṛ ḷ ṁ ḥ, .e dan è → é, ə ë → ĕ, dan (ejaan ilmiah) sh → ś
  const TITIK = { t: 'ṭ', d: 'ḍ', n: 'ṇ', s: 'ṣ', r: 'ṛ', l: 'ḷ', m: 'ṁ', h: 'ḥ' };
  const PANJANG = { a: 'ā', i: 'ī', u: 'ū' };
  const besar = (a, r) => (a !== a.toLowerCase() ? r.toUpperCase() : r);
  const ATURAN = [
    [/([aiu])([aiu])$/i, (m, a, b) => (a.toLowerCase() === b.toLowerCase() ? besar(a, PANJANG[a.toLowerCase()]) : m)],
    [/(^|[\\s\\p{L}'"(])\\.([tdnsrlmh])$/iu, (m, a, b) => a + besar(b, TITIK[b.toLowerCase()])],
    [/(^|[\\s\\p{L}'"(])\\.([eE])$/u, (m, a, b) => a + (b === 'E' ? 'É' : 'é')],
    [/[èÈ]$/, m => (m === 'È' ? 'É' : 'é')],
    [/[əëƏË]$/, m => (m === m.toLowerCase() ? 'ĕ' : 'Ĕ')],
    [/(s)(h)$/i, (m, a) => (window.AksaraKawi?.ejaan === 'sehari' ? m : besar(a, 'ś'))]
  ];
  document.addEventListener('input', e => {
    const el = e.target;
    if (!el.matches || !el.matches(%s) || e.isComposing) return;
    if (!/^insert(Text|CompositionText)?$/.test(e.inputType || 'insertText') || el.selectionStart !== el.selectionEnd) return;
    const pos = el.selectionStart, awal = el.value.slice(0, pos);
    for (const [re, f] of ATURAN) {
      const baru = awal.replace(re, f);
      if (baru === awal) continue;
      el.value = baru + el.value.slice(pos);
      el.setSelectionRange(baru.length, baru.length);
      break;
    }
  }, true);
  // Modal daftar semua pintasan: dibuka dari tautan [data-pintasan], ditutup juga dengan klik di luar kotaknya
  const dlg = document.getElementById('dlg-pintasan');
  if (dlg) document.addEventListener('click', e => {
    if (e.target.closest?.('[data-pintasan]')) { dlg.showModal(); window.lacak?.('pintasan_buka'); }
    else if (e.target === dlg) dlg.close();
  });
}
</script>''' % repr(pemilih)


# ---------------- Daftar semua pintasan (isi modal, dipakai halaman utama dan Dokumen) ----------------
def _baris(ketik, jadi, ket=''):
    kbd = '<br>'.join(f'<kbd>{k}</kbd>' for k in ketik.split('<br>'))
    return f'<tr><td>{kbd}</td><td class="jadi">{jadi}</td><td>{ket}</td></tr>'

def _tabel(*baris):
    return '<table class="tabel-pintasan"><thead><tr><th>Ketik</th><th>Jadi</th><th>Keterangan</th></tr></thead><tbody>' + ''.join(_baris(*b) for b in baris) + '</tbody></table>'

ISI = (
    '<h3>Langsung berubah saat diketik</h3>'
    '<p>Huruf di kotak tulisan langsung diganti, kursor tetap di tempatnya. Huruf besar tetap besar (<kbd>Aa</kbd> → Ā).</p>'
    + _tabel(
        ('.e', 'é', 'taling, misalnya <i>d.esa</i> → <i>désa</i>; berlaku di kedua ejaan'),
        ('aa ii uu', 'ā ī ū', 'vokal panjang'),
        ('.t .d .n', 'ṭ ḍ ṇ', 'konsonan retrofleks (ta, da, na murdha)'),
        ('.s', 'ṣ', 'sa murdha'),
        ('sh', 'ś', 'sa talawya; hanya di ejaan ilmiah'),
        ('.r', 'ṛ', 'vokal r (pa cĕrĕk); ketik dua kali untuk ṝ'),
        ('.l', 'ḷ', 'vokal l (nga lĕlĕt)'),
        ('.m', 'ṁ', 'cecak (anuswara)'),
        ('.h', 'ḥ', 'wignyan (wisarga)'),
        ('è · ë ə', 'é · ĕ', 'bila keyboard Anda punya huruf ini (di ponsel: tekan lama <kbd>e</kbd>)'),
    )
    + '<div class="cat-ilmiah-blok"><h3>Ejaan ilmiah</h3>'
    + _tabel(
        ('e', 'é', 'taling, seperti di kamus dan terbitan prasasti'),
        ('ĕ', 'ĕ', 'pĕpĕt: pakai tombol ĕ, atau ketik ë'),
    )
    + '</div>'
    + '<h3>Dibaca langsung</h3>'
    '<p>Tulisannya tidak berubah, tetapi aksaranya sudah benar.</p>'
    + _tabel(
        ('ng', 'ṅ', 'nga; di akhir suku kata menjadi cecak'),
        ('ny', 'ñ', 'nya'),
        ("n'g n'y", 'n + g, n + y', "tanda ' memisahkan huruf yang bukan satu bunyi"),
        ('kh gh ch jh<br>th dh ph bh', 'beraspirat', 'konsonan mahaprana, misalnya <i>bhakti</i>, <i>dharma</i>'),
        ('ai', 'ai', 'aikara (diftong)'),
        ('ê ē · ô ō', 'é · o', 'tidak perlu diketik; dikenali bila menempel teks dari kamus atau terbitan lain'),
        ('x', 'ks', ''),
        ('v f z q', 'w p j k', 'huruf serapan dibaca dengan bunyi terdekat'),
    )
    + '<div class="cat-sehari-blok"><h3>Ejaan sehari-hari (bawaan)</h3>'
    + _tabel(
        ('e', 'ĕ', 'pĕpĕt, seperti ejaan Indonesia: <i>sekar</i>, <i>kembang</i>'),
        ('.e é', 'é', 'taling: <i>d.esa</i> atau <i>désa</i>'),
        ('sy', 'ś', 'sa talawya; <kbd>sh</kbd> tidak diubah'),
        ('dh th', 'dh th', 'tetap beraspirat, supaya <i>dharma</i> tetap benar'),
    )
    + '</div>'
    '<h3>Angka dan tanda baca</h3>'
    + _tabel(
        ('0–9', 'angka Kawi', 'misalnya 1948 → <span class="ak">𑽑𑽙𑽔𑽘</span>'),
        (',', '<span class="ak">𑽃</span>', 'danda (carik)'),
        ('.', '<span class="ak">𑽄</span>', 'danda ganda (pada lingsa)'),
        ('! ? ; :', '! ? ; :', 'tidak diubah'),
        ('a i u é o …', 'aksara swara', 'vokal di awal kata ditulis dengan aksara swara'),
    )
)

CSS = (
    '.tabel-pintasan{width:100%;border-collapse:collapse;font-size:14px;margin:4px 0 12px}'
    '.tabel-pintasan th{text-align:left;font:600 12px var(--sans);color:var(--soft);padding:4px 8px;border-bottom:1px solid var(--line)}'
    '.tabel-pintasan td{padding:6px 8px;border-bottom:1px solid var(--line);vertical-align:top}'
    '.tabel-pintasan td:first-child{white-space:nowrap;line-height:1.9}'
    '.tabel-pintasan .jadi{font-family:var(--serif);font-size:17px;white-space:nowrap}'
    '.tabel-pintasan td:last-child{color:var(--soft);font-size:13px}'
    ".tabel-pintasan .ak{font-family:'Aksara Kawi','Noto Sans Kawi',sans-serif;font-size:1.2em}"
    '.dlg-pintasan kbd{font:600 13px ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--hover);border:1px solid var(--line);border-radius:6px;padding:1px 6px}'
    '.cat-sehari-blok{display:none}:root[data-ejaan=sehari] .cat-sehari-blok{display:block}:root[data-ejaan=sehari] .cat-ilmiah-blok{display:none}'
    '.tbl-pintasan{display:inline-flex;align-items:center;gap:6px;min-height:34px;padding:0 13px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:500 13px var(--sans);cursor:pointer}'
    '.tbl-pintasan:hover{background:var(--hover)}.tbl-pintasan svg{flex-shrink:0}'
    '.lihat-pintasan{font:inherit;font-weight:600;color:var(--aksen);background:none;border:0;padding:0;text-decoration:underline;cursor:pointer}'
)

def dialog():
    return ('<dialog id="dlg-pintasan" class="dlg-pintasan" aria-labelledby="dlg-pintasan-judul">'
            '<div class="dlg-kepala"><h2 id="dlg-pintasan-judul">Pintasan mengetik</h2>'
            '<form method="dialog"><button class="tbl tutup-pintasan" aria-label="Tutup">✕</button></form></div>'
            f'<div class="dlg-isi">{ISI}</div></dialog>')

# Gaya kotak dialog untuk halaman utama (halaman Dokumen sudah punya gaya dialog sendiri)
CSS_UTAMA = (
    '.dlg-pintasan{border:1px solid var(--line);border-radius:20px;background:var(--card);color:var(--ink);padding:0;width:min(640px,calc(100vw - 24px));max-height:calc(100dvh - 40px);box-shadow:0 30px 80px -20px rgba(0,0,0,.45)}'
    '.dlg-pintasan::backdrop{background:rgba(30,18,12,.45)}'
    '.dlg-pintasan .dlg-kepala{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:16px 18px 10px;position:sticky;top:0;background:var(--card);z-index:1}'
    '.dlg-pintasan h2{font:500 28px var(--serif);margin:0}'
    '.dlg-pintasan form{margin:0}'
    '.tutup-pintasan{flex:none;display:grid;place-items:center;width:38px;height:38px;min-height:0;padding:0;border-radius:50%;border:1px solid var(--line);background:var(--card);color:var(--ink);font-size:15px;cursor:pointer}'
    '.tutup-pintasan:hover{background:var(--hover)}'
    '.dlg-pintasan .dlg-isi{padding:0 20px 20px;font-size:14.5px;line-height:1.6}'
    '.dlg-pintasan h3{font:600 15px var(--sans);margin:14px 0 4px}'
    '.dlg-pintasan p{margin:0 0 6px;color:var(--soft);font-size:13.5px}'
)

TOMBOL = ('<button type="button" class="tbl-pintasan" data-pintasan title="Lihat semua pintasan mengetik" aria-label="Pintasan mengetik">'
          '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">'
          '<rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M7 14h10"/></svg><span class="lbl-pintasan">Pintasan</span></button>')
