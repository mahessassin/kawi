# Bangun ~/alih-aksara-kawi/index.html dari halaman Jawa
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def kawi(*teks, pasangan=True):
    js = 'const J=require(%s);console.log(JSON.stringify(%s.map(t=>J.alihAksara(t,{pasangan:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if pasangan else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(NAMA, SWASTI, SALAM, JUDUL, RAHAYU, KUTIPAN, WYANJANA, SANDH, SWARA_A, PASANGAN, ANGKA_A, PADA_A,
 BHIN, KAWI_A, TANYA_A, KAH) = kawi(
    'Mahésa Muhammad Élba', 'Swasti śrī śakawarṣātīta 1948', 'Swasti', 'Aksara Kawi', 'Rahayu', 'Kutipan',
    'Wyañjana', 'Sandhangan', 'Swara', 'Pasangan', 'Angka', 'Pada', 'Bhinnêka tunggal ika', 'Kawi', 'Pitakon', 'Ka')
CONTOH_PASANGAN, CONTOH_PANGKON = kawi('saptā', 'tan')[0], kawi('tan')[0]
KA = '\U00011F12'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Kawi (aksara Jawa Kuno) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Kawi · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Kawi Online: Latin ke Aksara Kawi (Jawa Kuno) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Kawi: Latin ⇄ aksara Kawi dengan pasangan')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/kawi')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/kawi'")
s = s.replace('aksara-jawa.png', 'aksara-kawi.png')
rep('content="#efe5d6" media', 'content="#ece4dc" media')
rep('content="#1e1712" media', 'content="#1b1513" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Kawi: tulisan {JUDUL} dan prasasti batu"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/NotoSansKawi-VF.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Kawi (aksara Jawa Kuno) dan sebaliknya, dengan pasangan, sandhangan, layar dan uraian tiap suku kata, ejaan ilmiah Jawa Kuno dengan ketikan mudah, editor gambar untuk meletakkan aksara di atas foto, serta kutipan kakawin dan prasasti. Tampilannya hangat berwarna tembaga dan batu, dengan prasasti batu bergaris halus yang bergoyang dan berkilau mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Kawi';src:url('fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+11F00-11F5F}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Kawi','Noto Sans Kawi'")
s = s.replace('"Aksara Jawa"', '"Aksara Kawi"')

# Palet tembaga dan batu
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);--g2:light-dark(#dbb69f,#664335);--g3:light-dark(#e5c8b6,#4e3328);--g4:light-dark(#ecdacd,#35241d);\n'
       ' --aksen:light-dark(#a24e2a,#eaa27c);\n'
       ' --lempeng-garis:light-dark(#7c3518,#eaa27c);--lempeng-isi:light-dark(#f3ede6,#2a221e);--kilau:light-dark(#ffffff,#f7d9c6);--bulan:light-dark(#f3e9e1,#241915);--aksen-ink:light-dark(#ffffff,#1d110c);\n'
       ' --bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);\n'
       ' --soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);\n'
       ' --aks:light-dark(#33231b,#f6ece6);')
for a, b in [('#3a2717', '#33231b'), ('%233a2717', '%2333231b'), ('#8b5a2b', '#a24e2a'), ('#e0b787', '#eaa27c'),
             ('#6e4520', '#7c3518'), ('#f8f1e6', '#f7ebe2')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "tembaga: ['#efcfb8', '#cf8f66']")
rep("sogan: ['#5a3518', '#26140a']", "perunggu: ['#5b2f1c', '#24120a']")
s = s.replace("['#a24e2a', 'soga']", "['#a24e2a', 'tembaga']").replace("['#33231b', 'cokelat sogan']", "['#33231b', 'cokelat tua']")

# ---------------- Hero: lempeng prasasti ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 708px}\n'
    '.lempeng-svg text{font-family:\'Aksara Kawi\',\'Noto Sans Kawi\',sans-serif;fill:var(--lempeng-garis)}\n'
    '.lempeng-svg .samar text{opacity:.45}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(100px,11vw,130px);height:calc(100% - clamp(230px,22vw,260px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:60px;right:-30px;height:180px;width:auto;max-width:none}')

BARIS = kawi("Allāh sub'hānahu wa ta'ālā,", 'swasti śrī śakawarṣātīta 1948,', 'Mahésa Muhammad Élba,', 'rahayu.')
import random
random.seed(11)
SAMAR = kawi('rwāneka dhātu winuwus buddha wiśwa bhinnêki rakwa ring apa kĕna', 'parwanosĕn mangka ng jinatwa kalawan śiwatatwa tunggal bhinnêka',
             'tunggal ika tan hana dharma mangrwa swasti śrī śakawarṣātīta', 'ring wulan kārttika tithi pañcamī śuklapakṣa wāra', 'tatkāla ikang wanua sīma kabeh')
# Bercak aus: elips tak beraturan berwarna batu yang menutupi sebagian pahatan
BERCAK = ''.join(f'<ellipse cx="{random.randint(110, 420)}" cy="{random.randint(445, 690)}" rx="{random.randint(14, 46)}" ry="{random.randint(6, 16)}" transform="rotate({random.randint(-12, 12)})" />' for _ in range(16))
AUS = ''.join(f'<text x="{116 + (k % 2) * 6}" y="{470 + k * 46}">{t}</text>' for k, t in enumerate(SAMAR))
LEMPENG = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".6"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
      <!-- Batu prasasti: puncak berbentuk kurawal, sisi dan dasar tidak rata, tertanam di tanah -->
      <clipPath id="dalam-batu"><rect x="104" y="440" width="306" height="262"/></clipPath>
      <path id="batu" d="M98,706 C95,640 92,560 93,480 C94,400 96,330 99,282 C101,248 104,226 110,206 C152,190 198,166 232,128 C246,112 254,96 262,74 C270,96 278,112 292,128 C326,166 372,190 414,206 C420,226 424,250 426,284 C429,332 431,400 431,480 C432,560 429,640 426,706 C380,712 330,708 262,710 C196,712 148,708 98,706 Z"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="370" r="230" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
      <path d="M300,520 C360,506 410,534 470,520 S560,508 600,518"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Pahatan dalam aksara Kawi: nama Allah Subhanahu wa Ta'ala, rumus pembuka prasasti dengan tahun 1948 Saka (2026 M),
           nama pembuat "Mahésa Muhammad Élba", dan "rahayu" (sejahtera). Baris bawah dibuat seperti pahatan yang sudah aus. -->
      <g id="lempeng" role="presentation">
        <use href="#batu" transform="translate(14 6)" fill="var(--g2)"/>
        <use href="#batu" fill="var(--lempeng-isi)"/>
        <use href="#batu" fill="url(#kilau)"/>
        <g fill="none" stroke="var(--lempeng-garis)" stroke-linecap="round" stroke-linejoin="round">
          <use href="#batu" stroke-width="3.2"/>
          <path d="M120,236 C190,228 330,228 404,238" stroke-width="1.3" opacity=".4"/>
          <path d="M140,690 l12,-20 l-5,-12 l10,-18" stroke-width="1.2" opacity=".4"/>
          <path d="M392,250 l-8,14 l6,10 l-6,12" stroke-width="1.2" opacity=".35"/>
          <path d="M300,150 l-6,12" stroke-width="1.2" opacity=".35"/>
        </g>
        <g fill="var(--lempeng-garis)" opacity=".18">
          <circle cx="136" cy="420" r="2"/><circle cx="398" cy="430" r="2.5"/><circle cx="170" cy="660" r="1.8"/><circle cx="360" cy="672" r="2"/><circle cx="290" cy="186" r="1.6"/><circle cx="214" cy="170" r="1.4"/>
        </g>
        <g clip-path="url(#dalam-batu)">
          <g font-size="24" opacity=".22">{AUS}</g>
          <g fill="var(--lempeng-isi)" opacity=".85" transform="rotate(0)">{BERCAK}</g>
        </g>
        <text x="262" y="200" font-size="30" text-anchor="middle">{chr(0x11F47)}</text>
        <g font-size="25">
          <text x="118" y="282">{BARIS[0]}</text>
          <text x="118" y="326">{BARIS[1]}</text>
          <text x="118" y="370" class="nama">{BARIS[2]}</text>
          <text x="118" y="414">{BARIS[3]}</text>
        </g>
      </g>
      <path d="M40,708 C120,700 180,716 262,710 C350,704 420,716 486,706" fill="none" stroke="var(--g1)" stroke-width="2" stroke-linecap="round"/>
      <path d="M70,730 C150,724 230,736 300,730 C360,726 420,734 460,728" fill="none" stroke="var(--g1)" stroke-width="1.4" stroke-linecap="round" opacity=".7"/>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', LEMPENG + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: prasasti batu memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik prasasti: kilau menyapu permukaan batu")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -80 + (1 - (1 - p) ** 3) * 600;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Aksara Kawi';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../jawa/" title="Alih aksara Jawa">Aksara Jawa</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Kawi</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#kutipan">Kutipan</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="kaw-Kawi">{SALAM}</span> Swasti, salam sejahtera</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Kawi</i></h1>')
# Tautan ke Belajar aksara Kawi (bagian JAWA-SAJA untuk Belajar Jawa sudah dibuang)
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#kutipan">Kutipan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa" href="../jawa/">Aksara Jawa</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara prasasti dan lontar Jawa Kuno. Ketik dalam huruf Latin, aksara Kawi langsung muncul, lengkap dengan pasangan, sandhangan, dan layar. Bisa juga sebaliknya.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const J=require(%s);console.log(JSON.stringify(J.analisis("Aksara Kawi").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Kawi di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
HURUF_KHUSUS = [('ā', 'a panjang'), ('ī', 'i panjang'), ('ū', 'u panjang'), ('é', 'taling (sama dengan e)'), ('ĕ', 'pĕpĕt'),
                ('ṛ', 'r vokal (pa cĕrĕk)'), ('ṝ', 'r vokal panjang'), ('ḷ', 'l vokal (nga lĕlĕt)'),
                ('ṅ', 'nga'), ('ñ', 'nya'), ('ṭ', 'ṭa retrofleks'), ('ḍ', 'ḍa retrofleks'), ('ṇ', 'ṇa retrofleks'),
                ('ś', 'śa (sa palatal)'), ('ṣ', 'ṣa (sa retrofleks)'), ('ṁ', 'cĕcak (anusvara)'), ('ḥ', 'wignyan (visarga)')]
papan = ''.join(f'<button type="button" data-h="{h}" title="{t}" aria-label="{h}, {t}">{h}</button>' for h, t in HURUF_KHUSUS)
potong('<span class="lbl-alat"><button type="button" id="tik-e-hp"', '<button type="button" id="hapus-hp"',
       '<span class="lbl-alat"><button type="button" id="hapus-hp"')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    f'''<textarea id="latin" spellcheck="false" autocomplete="off">Swasti śrī śakawarṣātīta.
Bhinnêka tunggal ika tan hana dharma mangrwa.</textarea>
      <div class="papan hanya-maju" id="papan" role="group" aria-label="Sisipkan huruf berdiakritik">{papan}</div>''')
potong('        <button type="button" id="tik-e" class="hanya-maju">Sisipkan é</button>', '<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>',
       '<button type="button" id="pb-acak" class="hanya-maju">Kutipan acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Kawi di sini. Hasilnya memakai ejaan ilmiah Jawa Kuno (ā, ṅ, ś, dan seterusnya).</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       '<p class="cat hanya-maju">Ejaan ilmiah Jawa Kuno: <b>e</b> = taling, <b>ĕ</b> = pĕpĕt, <b>o</b> = taling tarung. '
       'Ketikan mudah: <b>aa ii uu</b> → ā ī ū, <b>ng</b> → ṅ, <b>ny</b> → ñ, <b>sh</b> → ś, <b>.t .d .n .s .r .m .h</b> → ṭ ḍ ṇ ṣ ṛ ṁ ḥ (<b>n\'y</b> untuk n + y), atau pakai tombol huruf di atas. '
       'Vokal di awal kata ditulis dengan aksara swara. Koma dan titik menjadi danda <span class="aks">𑽃</span> dan danda ganda <span class="aks">𑽄</span>.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Kawi</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', '<div id="hasil" class="aks" lang="kaw-Kawi" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Kawi di aplikasi lain?</b> Aksara Kawi baru masuk Unicode pada 2022, jadi banyak perangkat belum punya fontnya. Pasang Noto Sans Kawi agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Kawi">Font Noto</a>')

# CSS papan huruf
rep('.e-cepat{display:none}',
    '.e-cepat{display:none}\n'
    '.papan{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0}\n'
    '.papan button{min-width:40px;min-height:36px;padding:0 10px;font:400 20px/1 var(--serif);color:var(--aksen);background:var(--hover);border-color:var(--line)}\n'
    '.papan button:hover{border-color:var(--aksen)}')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #hapus{display:none}\n  .papan{order:2;margin:8px 0 0}.papan button{min-width:36px;min-height:38px;padding:0 8px}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;", "  const { alihAksara, analisis, balik, WYANJANA, SWARA } = window.AksaraKawi;")
s = s.replace("'aksj-'", "'aksk-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Kawi')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Kawi';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Kawi' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'kaw-Kawi' : 'kaw';\n    latin.lang = a === 'maju' ? 'kaw' : 'kaw-Kawi';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Swasti', 'Majapahit', 'Airlangga', 'sang hyang', 'dharma', 'Prapañca', 'Kṛtanagara', 'Jñānasiddhi', 'Rahayu'];")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const K = n => String.fromCodePoint(n);
  const KONS = ['k', 'kh', 'g', 'gh', 'ṅ', 'c', 'ch', 'j', 'jh', 'ñ', 'ṭ', 'ṭh', 'ḍ', 'ḍh', 'ṇ', 't', 'th', 'd', 'dh', 'n', 'p', 'ph', 'b', 'bh', 'm', 'y', 'r', 'l', 'w', 'ś', 'ṣ', 's', 'h', 'jñ'];
  $('g-swara').innerHTML = ['a', 'ā', 'i', 'ī', 'u', 'ū', 'ṛ', 'ṝ', 'ḷ', 'ḹ', 'e', 'ai', 'o'].map(l => tile(SWARA[l], l)).join('');
  $('g-wyanjana').innerHTML = KONS.map(l => tile(WYANJANA[l], l + 'a')).join('');
  // Pasangan ditampilkan menempel pada lingkaran titik (◌) sebagai pengganti aksara di depannya
  $('g-pasangan').innerHTML = KONS.map(l => tile('◌' + K(0x11F42) + WYANJANA[l], l + 'a')).join('');
  const SANDHANGAN = [['kā', 'tarung'], ['ki', 'wulu'], ['kī', 'wulu dirgha'], ['ku', 'suku'], ['kū', 'suku dirgha'], ['kṛ', 'ṛ'], ['kṝ', 'ṛ panjang'],
    ['ke', 'taling'], ['kai', 'dirgha mure'], ['ko', 'taling tarung'], ['kĕ', 'pĕpĕt'], ['kaṁ', 'cĕcak'], ['kam̐', 'ardhacandra'], ['kah', 'wignyan'], ['kar', 'layar'], ['k', 'pangkon']];
  $('g-sandhangan').innerHTML = SANDHANGAN.map(([l, n]) => tile(l === 'kar' ? K(0x11F12) + K(0x11F02) + '◌' : alihAksara(l), l, n, l === 'kar' ? 'kar' : l)).join('')
    // Tarung bentuk lain: hanya variasi tulisan, tidak punya ejaan Latin sendiri
    + tile(K(0x11F12) + K(0x11F35), 'kā', 'tarung bentuk lain', '');
  $('g-angka').innerHTML = [...Array(10)].map((_, i) => tile(K(0x11F50 + i), String(i))).join('');
  const PADA = [[0x11F43, ',', 'danda'], [0x11F44, '.', 'danda ganda'], [0x11F45, '', 'tanda bagian'], [0x11F46, '', 'tanda bagian lain'], [0x11F47, '', 'bunga'], [0x11F48, '', 'pengisi ruang'],
    [0x11F49, '', 'titik'], [0x11F4A, '', 'titik dua'], [0x11F4B, '', 'titik tiga'], [0x11F4C, '', 'lingkaran'], [0x11F4D, '', 'lingkaran penuh'], [0x11F4E, '', 'pilin'], [0x11F4F, '', 'pilin penutup']];
  $('g-pada').innerHTML = PADA.map(([c, l, n]) => tile(K(c), l, n, l || K(c))).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
  // Papan huruf berdiakritik di bawah kotak Latin; tidak mengambil fokus agar keyboard HP tetap terbuka
  $('papan').addEventListener('pointerdown', e => { if (e.target.closest('button')) e.preventDefault(); });
  $('papan').addEventListener('click', e => { const b = e.target.closest('button[data-h]'); if (b) sisip(b.dataset.h); });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font Noto Sans Kawi agar aksaranya tampil, atau pakai Buat gambar.' : 'Tersalin';")
potong("  $('tik-e').addEventListener('click', () => sisip('é'));", "  $('hapus-hp').addEventListener('click', () => $('hapus').click());",
       "  $('hapus-hp').addEventListener('click', () => $('hapus').click());")

# ---------------- Kutipan (pengganti paribasan) ----------------
KUTIPAN_DATA = [
    {'l': 'Bhinnêka tunggal ika tan hana dharma mangrwa.', 'a': 'Berbeda-beda, tetapi satu jua; tidak ada kebenaran yang mendua.',
     's': 'Kakawin Sutasoma 139.5, Mpu Tantular, abad ke-14'},
    {'l': 'Rwāneka dhātu winuwus Buddha Wiśwa,\nbhinnêki rakwa ring apa kĕna parwanosĕn,\nmangka ng Jinatwa kalawan Śiwatatwa tunggal,\nbhinnêka tunggal ika tan hana dharma mangrwa.',
     'a': 'Konon Buddha dan Siwa disebut dua zat yang berbeda. Memang berbeda, tetapi bagaimana membedakannya sekilas pandang? Sebab hakikat Jina (Buddha) dan hakikat Siwa itu satu. Berbeda-beda, tetapi satu jua; tidak ada kebenaran yang mendua.',
     's': 'Kakawin Sutasoma 139.5, bait lengkap'},
    {'l': "Ambĕk sang paramārthapaṇḍita huwus limpad sakêng śūn'yatā.", 'a': 'Batin sang bijak yang memahami hakikat tertinggi telah menembus kehampaan.',
     's': 'Kakawin Arjunawiwāha 1.1, Mpu Kanwa, abad ke-11'},
    {'l': 'Swasti śrī śakawarṣātīta.', 'a': 'Selamat sejahtera! Tahun Saka yang telah berlalu … Rumusan pembuka prasasti sebelum menyebut tanggal.',
     's': 'Pembuka baku prasasti Jawa Kuno'},
    {'l': 'Lamun huwus kalah nusantara isun amukti palapa.', 'a': 'Jika Nusantara telah takluk, barulah aku melepas puasa (palapa).',
     's': 'Sumpah Palapa Gajah Mada, dalam Pararaton (Jawa Pertengahan)'},
]
for k in KUTIPAN_DATA:
    k['x'] = kawi(k['l'])[0]
kartu_kutipan = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="kaw-Kawi">{html.escape(k['x']).replace(chr(10), '<br>')}</p><p class="l" lang="kaw">{html.escape(k['l'].replace("n'y", 'ny')).replace(chr(10), '<br>')}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(KUTIPAN_DATA))
KUTIPAN_HTML = f'''<section class="kt" id="kutipan"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{KUTIPAN}</span> Kakawin dan prasasti</p>
    <h2>Kutipan Jawa Kuno</h2>
    <p class="isi">Petikan terkenal dari kakawin dan prasasti, ditulis ulang dalam aksara Kawi. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu_kutipan}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', KUTIPAN_HTML)

KUTIPAN_CSS = '''
/* Kutipan Jawa Kuno */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:26px;line-height:2;color:var(--aks);margin:0}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', KUTIPAN_CSS + '\n/* Arah & uraian */')

KUTIPAN_JS = '''<script>
{
  // Kutipan Jawa Kuno: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraKawi;
  const $ = id => document.getElementById(id);
  const KUTIPAN = %s;
  const isi = t => { window.pilihEjaan?.('ilmiah'); const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  // Ikuti pilihan spasi di alat alih aksara
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').innerHTML = alihAksara(KUTIPAN[f.dataset.i], { pasangan: true, spasi, ejaan: 'ilmiah' }).replace(/\\n/g, '<br>'); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = KUTIPAN[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.pilihEjaan?.('ilmiah'); window.editorAksara?.muat(t, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kutipan acak" di alat alih aksara (hanya yang pendek)
  const pendek = KUTIPAN.filter(t => !t.includes('\\n'));
  $('pb-acak').addEventListener('click', () => isi(pendek[Math.floor(Math.random() * pendek.length)]));
}
</script>''' % json.dumps([k['l'] for k in KUTIPAN_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', KUTIPAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan sandhangan</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">7 pelajaran aksara Kawi</a>, lengkap dengan latihan.</p>
  </div>
  <h3>Swara <span class="aks" aria-hidden="true">{SWARA_A}</span><small>vokal mandiri, untuk vokal di awal kata atau sesudah vokal lain</small></h3>
  <div class="grid" id="g-swara"></div>
  <h3>Wyañjana <span class="aks" aria-hidden="true">{WYANJANA}</span><small>konsonan, urutan Sanskerta: tenggorok, langit-langit, rongga atas, gigi, bibir</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Pasangan <span class="aks" aria-hidden="true">{PASANGAN}</span><small>konsonan kedua dalam gugus, muncul otomatis sesudah konsonan mati</small></h3>
  <div class="grid" id="g-pasangan"></div>
  <h3>Sandhangan <span class="aks" aria-hidden="true">{SANDH}</span><small>tanda vokal, penutup suku kata, layar, pangkon</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Angka <span class="aks" aria-hidden="true">{ANGKA_A}</span><small>angka Kawi</small></h3>
  <div class="grid" id="g-angka"></div>
  <h3>Pada <span class="aks" aria-hidden="true">{PADA_A}</span><small>tanda baca dan hiasan naskah</small></h3>
  <div class="grid" id="g-pada"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
CONTOH_KARMA = kawi('karma')[0]
FAQ = [
    ('Apa itu aksara Kawi?',
     'Aksara Kawi, disebut juga aksara Jawa Kuno, dipakai di Nusantara kira-kira dari abad ke-8 sampai ke-16 untuk menulis bahasa Jawa Kuno (bahasa Kawi), Sanskerta, dan Melayu Kuno, di prasasti batu, lempeng tembaga, dan lontar. Aksara ini berkembang dari aksara Pallawa dan menjadi leluhur aksara Jawa, Bali, dan Sunda. Hurufnya terdiri atas aksara swara (vokal), wyañjana (konsonan), pasangan, sandhangan, angka, dan pada (tanda baca). Aksara Kawi masuk Unicode pada versi 15.0 tahun 2022.',
     f'Aksara Kawi, disebut juga aksara Jawa Kuno, dipakai di Nusantara kira-kira dari abad ke-8 sampai ke-16 untuk menulis bahasa Jawa Kuno (bahasa Kawi), Sanskerta, dan Melayu Kuno, di prasasti batu, lempeng tembaga, dan lontar. Aksara ini berkembang dari aksara Pallawa dan menjadi leluhur aksara <a href="../jawa/">Jawa</a>, <a href="../bali/">Bali</a>, dan <a href="../sunda/">Sunda</a>. Hurufnya terdiri atas <a href="#huruf">aksara swara</a> (vokal), wyañjana (konsonan), pasangan, sandhangan, angka, dan pada (tanda baca). Aksara Kawi masuk Unicode pada versi 15.0 tahun 2022.'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Kawi?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Kawi langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya rma pada karma = layar, lalu ma. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Kawi langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>rma</i> pada <i>karma</i> <span class="aks" lang="kaw-Kawi">{CONTOH_KARMA}</span> = layar, lalu ma. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Bagaimana menulis ā, ṅ, ṭ, ś, dan huruf berdiakritik lainnya?',
     'Alat ini memakai ejaan ilmiah Jawa Kuno. Huruf berdiakritik bisa diketik dengan tombol di bawah kotak Latin, atau dengan ketikan mudah: aa, ii, uu menjadi ā, ī, ū; ng menjadi ṅ; ny menjadi ñ; sh menjadi ś; .t .d .n .s .r .m .h menjadi ṭ ḍ ṇ ṣ ṛ ṁ ḥ. Untuk n dan y yang terpisah, seperti pada śūnyatā, tulis n\'y. Huruf e dibaca taling, ĕ dibaca pĕpĕt, dan o ditulis dengan taling tarung.',
     'Alat ini memakai ejaan ilmiah Jawa Kuno. Huruf berdiakritik bisa diketik dengan tombol di bawah kotak Latin, atau dengan ketikan mudah: <b>aa, ii, uu</b> menjadi ā, ī, ū; <b>ng</b> menjadi ṅ; <b>ny</b> menjadi ñ; <b>sh</b> menjadi ś; <b>.t .d .n .s .r .m .h</b> menjadi ṭ ḍ ṇ ṣ ṛ ṁ ḥ. Untuk n dan y yang terpisah, seperti pada <i>śūnyatā</i>, tulis <b>n\'y</b>. Huruf <b>e</b> dibaca taling, <b>ĕ</b> dibaca pĕpĕt, dan <b>o</b> ditulis dengan taling tarung. Huruf ê dan ô dalam kutipan kakawin (misalnya <i>Bhinnêka</i>) juga dibaca taling dan taling tarung.'),
    ('Apa itu pasangan, pangkon, dan layar dalam aksara Kawi?',
     'Setiap aksara Kawi berbunyi vokal a. Konsonan mati di tengah kata disambung dengan pasangan, yaitu bentuk kecil konsonan berikutnya di bawah atau di sampingnya. Konsonan mati di akhir kata ditandai pangkon. Bunyi r sebelum konsonan ditulis dengan layar (repha) di atas konsonan berikutnya, sedangkan ṅ dan h di akhir suku kata ditulis dengan cĕcak dan wignyan. Prasasti dan lontar ditulis tanpa spasi, sehingga konsonan akhir kata menyatu dengan kata berikutnya; alat ini juga menulis seperti itu. Pilih Berspasi bila ingin kata-kata dipisah agar mudah dibaca; konsonan di akhir kata lalu ditulis dengan pangkon.',
     f'Setiap aksara Kawi berbunyi vokal a. Konsonan mati di tengah kata disambung dengan <b>pasangan</b>, yaitu bentuk kecil konsonan berikutnya di bawah atau di sampingnya: <i>saptā</i> <span class="aks" lang="kaw-Kawi">{CONTOH_PASANGAN}</span>. Konsonan mati di akhir kata ditandai <b>pangkon</b>: <i>tan</i> <span class="aks" lang="kaw-Kawi">{CONTOH_PANGKON}</span>. Bunyi r sebelum konsonan ditulis dengan <b>layar</b> (repha) di atas konsonan berikutnya: <i>karma</i> <span class="aks" lang="kaw-Kawi">{CONTOH_KARMA}</span>. Bunyi ṅ dan h di akhir suku kata ditulis dengan cĕcak dan wignyan. Prasasti dan lontar ditulis tanpa spasi, sehingga konsonan akhir kata menyatu dengan kata berikutnya (<i>tan ana</i> dibaca dan ditulis <i>ta-na-na</i>); alat ini juga menulis seperti itu. Pilih <b>Berspasi</b> bila ingin kata-kata dipisah agar mudah dibaca; konsonan di akhir kata lalu ditulis dengan pangkon.'),
    ('Kenapa aksara Kawi tampil kotak-kotak?',
     'Aksara Kawi baru masuk Unicode pada 2022, jadi banyak perangkat belum punya fontnya. Pasang font Noto Sans Kawi. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar.',
     'Aksara Kawi baru masuk Unicode pada 2022, jadi banyak perangkat belum punya fontnya. Pasang font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Kawi">Noto Sans Kawi</a>. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>.'),
    ('Apakah alih aksara Kawi ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Kawi ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, alih aksara Jawa, dan font Sunda Pasangan.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    daftar.append(f'''    <details{' open' if i == 0 else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat <a href="../sunda/">alih aksara Sunda</a>, <a href="../jawa/">alih aksara Jawa</a>, dan font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Kawi</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/kawi/'; node['image'] = 'https://aksara.terus.in/kawi/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/kawi/#aplikasi'; node['name'] = 'Alih Aksara Kawi'
        node['url'] = 'https://aksara.terus.in/kawi/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/kawi/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Kawi', 'Alih aksara aksara Kawi ke Latin', 'Ejaan ilmiah Jawa Kuno dengan ketikan mudah',
                               'Pasangan, pangkon, dan layar', 'Uraian tiap suku kata', 'Editor gambar aksara Kawi', 'Kutipan kakawin dan prasasti']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/kawi/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="kaw-Kawi">{RAHAYU}<small>Rahayu</small></div>\n    <p class="nuhun">Terima kasih kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Kawi di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Kawi">Noto Sans Kawi</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../jawa/">alih aksara Jawa</a>, <a href="../sunda/">alih aksara Sunda</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Noto Sans Kawi © The Noto Project Authors, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Kawi%20lengkap%20dengan%20pasangannya')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fkawi%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraKawi')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraKawi.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Rahayu', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Swasti',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Bhinnêka tunggal ika\\ntan hana dharma mangrwa.', jenis: 'dua', ukuran: 84, ukuranLatin: 32, y: .46 })")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';",
    "  const HURUF_POLA = [...'" + ''.join(chr(c) for c in range(0x11F12, 0x11F33)) + "'];")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Kawi di aksara.terus.in/kawi';")
rep("document.fonts.load('400 100px \"Aksara Kawi\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Kawi\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Kawi\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Kawi\"', '{KA}'),")
# tombol é dan murda/swara di editor → ĕ
potong('<button type="button" id="g-tik-e" title="Sisipkan é" aria-label="Sisipkan é">é</button>', 'aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>',
       '<button type="button" id="g-tik-e" title="Sisipkan ĕ (pĕpĕt)" aria-label="Sisipkan ĕ">ĕ</button>')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')
rep("const t = $('g-src'); t.setRangeText('é', t.selectionStart, t.selectionEnd, 'end');",
    "const t = $('g-src'); t.setRangeText('ĕ', t.selectionStart, t.selectionEnd, 'end');")

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Kawi').replace('alih aksara Jawa ini', 'alih aksara Kawi ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/kawi')
s = s.replace('aksara Jawa', 'aksara Kawi').replace('Aksara Jawa', 'Aksara Kawi')
# tautan antarsitus yang sengaja ke Jawa
s = s.replace('<a href="../jawa/" title="Alih aksara Kawi">Aksara Kawi</a>', '<a href="../jawa/" title="Alih aksara Jawa">Aksara Jawa</a>')
s = s.replace('<a class="ganti-basa" href="../jawa/">Aksara Kawi</a>', '<a class="ganti-basa" href="../jawa/">Aksara Jawa</a>')
s = s.replace('<a href="../jawa/">alih aksara Kawi</a>', '<a href="../jawa/">alih aksara Jawa</a>')
s = s.replace('aksara <a href="../jawa/">Kawi</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', 'lang="kaw-Kawi"')

# Metrik Noto Sans Kawi: naik ~1,02 em, turun ~0,9 em
rep('#hasil{min-height:240px;color:var(--aks);font-size:var(--ukuran,24px);line-height:1.9;', '#hasil{min-height:240px;color:var(--aks);font-size:var(--ukuran,24px);line-height:2.1;')
rep('.pamit{font-size:clamp(40px,5vw,60px);color:var(--ink);line-height:1.9}', '.pamit{font-size:clamp(40px,5vw,60px);color:var(--ink);line-height:2.1}')
rep('.kutip .aks{font-size:26px;line-height:2;', '.kutip .aks{font-size:26px;line-height:2.15;')
rep('h: L.ukuran * 1.85, garis: 1', 'h: L.ukuran * 2.0, garis: 1')
rep(': L.ukuran * 1.85) + pad * 1.4', ': L.ukuran * 2.0) + pad * 1.4')
rep('const by = y + b.s * .95;', 'const by = y + b.s * (b.latin ? .95 : 1.05);')
GAMBAR_A, = kawi('Gambar')
rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep('/* Paribasan */', '/* Kepala bagian kutipan */')
assert not re.search('[\uA980-\uA9DF]', s), 'masih ada aksara Jawa'
# Motif khas Kawi untuk pola editor dan latar bagian Huruf
# ---------------- Pilihan ejaan dan koreksi ketikan ----------------
# Contoh sandhangan di bagian Huruf memakai ejaan ilmiah (ke = taling), tidak mengikuti pilihan pengunjung
rep("tile(l === 'kar' ? K(0x11F12) + K(0x11F02) + '◌' : alihAksara(l), l, n,", "tile(l === 'kar' ? K(0x11F12) + K(0x11F02) + '◌' : alihAksara(l, { ejaan: 'ilmiah' }), l, n,")
import ketik
rep('<span class="lbl-alat"><button type="button" id="hapus-hp"',
    '<span class="lbl-alat"><span class="seg seg-ejaan" id="ejaan" role="group" aria-label="Ejaan Latin">'
    '<button type="button" data-ejaan="ilmiah" aria-pressed="false" title="Ejaan ilmiah Jawa Kuno: e = taling, ĕ = pĕpĕt">Ilmiah</button>'
    '<button type="button" data-ejaan="sehari" aria-pressed="true" title="Seperti ejaan Indonesia dan Jawa modern: e = pĕpĕt, é = taling">Sehari-hari</button></span>' + ketik.TOMBOL +
    '<button type="button" id="hapus-hp"')
rep('.e-cepat{display:none}', '.e-cepat{display:none}\n'
    '.lbl-baris{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}\n'
    '.lbl-alat{display:flex;gap:8px;align-items:center}\n'
    '.seg-ejaan button{min-height:30px;padding:0 11px;font-size:12.5px}.lbl-alat .tbl-pintasan{min-height:30px;padding:0 11px;font-size:12.5px}\n.lbl-alat button{white-space:nowrap}\n@media(max-width:440px){.lbl-alat .tbl-pintasan{padding:0 9px}.lbl-alat .lbl-pintasan{display:none}}\n'
    '.cat-sehari{display:none}:root[data-ejaan=sehari] .cat-ilmiah{display:none}:root[data-ejaan=sehari] .cat-sehari{display:inline}\n'
    + ketik.CSS + ketik.CSS_UTAMA)
rep('<p class="cat hanya-maju">Ejaan ilmiah Jawa Kuno: <b>e</b> = taling, <b>ĕ</b> = pĕpĕt, <b>o</b> = taling tarung. '
    'Ketikan mudah: <b>aa ii uu</b> → ā ī ū, <b>ng</b> → ṅ, <b>ny</b> → ñ, <b>sh</b> → ś, <b>.t .d .n .s .r .m .h</b> → ṭ ḍ ṇ ṣ ṛ ṁ ḥ (<b>n\'y</b> untuk n + y), atau pakai tombol huruf di atas. ',
    '<p class="cat hanya-maju"><span class="cat-ilmiah">Ejaan ilmiah Jawa Kuno: <b>e</b> = taling, <b>ĕ</b> = pĕpĕt, <b>o</b> = taling tarung.</span>'
    '<span class="cat-sehari">Ejaan sehari-hari: <b>e</b> = pĕpĕt, <b>.e</b> atau <b>é</b> = taling, <b>o</b> = taling tarung, <b>sy</b> = ś.</span> '
    'Ketikan mudah: <b>aa</b> → ā, <b>.t</b> → ṭ, <b>.s</b> → ṣ, <span class="cat-ilmiah"><b>sh</b> → ś, </span><b>ng</b> → ṅ, <b>ny</b> → ñ, dan lainnya (<button type="button" class="lihat-pintasan" data-pintasan>lihat semua pintasan</button>), atau pakai tombol huruf di atas. ')
rep('<p class="cat hanya-balik">Tempel tulisan aksara Kawi di sini. Hasilnya memakai ejaan ilmiah Jawa Kuno (ā, ṅ, ś, dan seterusnya).</p>',
    '<p class="cat hanya-balik">Tempel tulisan aksara Kawi di sini. Hasilnya mengikuti ejaan yang dipilih: ilmiah (ĕ untuk pĕpĕt) atau sehari-hari (e untuk pĕpĕt, é untuk taling).</p>')
rep("  $('m-spasi').addEventListener('click', () => setSpasi(true));",
    """  $('m-spasi').addEventListener('click', () => setSpasi(true));
  // Pilihan ejaan Latin: ilmiah (e = taling) atau sehari-hari (e = pĕpĕt); kutipan kakawin selalu dibaca ilmiah
  const tombolEjaan = [...document.querySelectorAll('#ejaan button')];
  const setEjaan = e => {
    window.AksaraKawi.aturEjaan(e); simpan('ejaan', window.AksaraKawi.ejaan);
    document.documentElement.dataset.ejaan = window.AksaraKawi.ejaan;
    tombolEjaan.forEach(b => b.setAttribute('aria-pressed', b.dataset.ejaan === window.AksaraKawi.ejaan));
    tulis(); window.editorAksara?.segarkan?.();
  };
  tombolEjaan.forEach(b => b.addEventListener('click', () => { setEjaan(b.dataset.ejaan); window.lacak?.('ejaan', { ejaan: b.dataset.ejaan }); }));
  window.pilihEjaan = e => { if (e !== window.AksaraKawi.ejaan) setEjaan(e); };
  setEjaan(ambil('ejaan') === 'ilmiah' ? 'ilmiah' : 'sehari');""")
s = s.replace('</body>', ketik.dialog() + '\n' + ketik.skrip('#latin, #g-src') + '\n</body>', 1) if s.count('</body>') == 1 else s
assert s.count('</body>') == 1, s.count('</body>')
import motif, hias
s = motif.pasang(s, 'kawi', '#33231b')
s = hias.pasang(s, [('{', '𑽎', 'pilin, hiasan pembuka (atau ketik {)'), ('}', '𑽏', 'pilin penutup (atau ketik })'), ('𑽅', '𑽅', 'tanda bagian'), ('𑽆', '𑽆', 'tanda bagian lain'), ('𑽇', '𑽇', 'bunga'), ('𑽈', '𑽈', 'pengisi ruang'), ('𑽌', '𑽌', 'lingkaran'), ('𑽍', '𑽍', 'lingkaran penuh'), ('𑽉', '𑽉', 'titik'), ('𑽊', '𑽊', 'titik dua'), ('𑽋', '𑽋', 'titik tiga')], 'Aksara Kawi', bingkai=('𑽎', '𑽏', 'pilin'),
               catatan=' Ketik <b>{</b> dan <b>}</b> untuk pilin pembuka dan penutup <span class="aks">𑽎 𑽏</span>; tanda hiasan lain ada di bawah Contoh.')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
print('selesai', len(s))
