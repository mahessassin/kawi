# Papan "Tanda hiasan" di bawah Contoh, dan (opsional) bingkai pembuka-penutup di pembuat gambar.
# Dipasang pada halaman hasil bangun (sesudah semua rep), dengan jangkar dari halaman Jawa.

def _rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:90])
    return s.replace(a, b)

def pasang(s, hias, font, bingkai=None, catatan=None):
    """hias: [(yang disisipkan, glif, nama)]; font: nama @font-face aksara;
    bingkai: (pembuka, penutup, label) untuk pembuat gambar; catatan: HTML tambahan di akhir catatan alat."""
    s = _rep(s, ".contoh button:active{transform:translateY(1px)}\n", ".contoh button:active{transform:translateY(1px)}\n"
        ".papan-hias{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:16px}\n"
        ".papan-hias::before{content:'Tanda hiasan';width:100%;font-size:13px;letter-spacing:.04em;color:var(--soft)}\n"
        ".papan-hias button.aks{min-width:46px;min-height:42px;padding:0 12px;border-radius:12px;background:var(--hover);font-size:24px;font-weight:400;line-height:1}\n"
        ".papan-hias button.aks:hover{border-color:var(--aksen);color:var(--aksen)}\n"
        f".kartu[data-arah=maju] #latin{{font-family:var(--serif),'{font}',sans-serif}}\n"
        f"#g-src{{font-family:var(--serif),'{font}',sans-serif}}\n"
        "@media (max-width:640px){.papan-hias{order:8}}\n"
        + ("#g-hias-baris .aks{font-size:17px;line-height:1}\n.gb-panel.kosong #g-hias-baris{display:none}\n" if bingkai else ''))
    s = _rep(s, '      <div class="row contoh" id="contoh" aria-label="Contoh"></div>\n',
        '      <div class="row contoh" id="contoh" aria-label="Contoh"></div>\n'
        '      <div class="papan-hias hanya-maju" id="papan-hias" role="group" aria-label="Sisipkan tanda hiasan">'
        + ''.join(f'<button type="button" class="aks" data-s="{t}" title="{n}" aria-label="Sisipkan {n}">{g}</button>' for t, g, n in hias) + '</div>\n')
    s = _rep(s, "  const sisip = s => {",
        "  $('papan-hias').addEventListener('click', e => { const b = e.target.closest('button'); if (b) sisip(b.dataset.s); });\n  const sisip = s => {")
    if catatan:
        i = s.index('<p class="cat hanya-maju">'); j = s.index('</p>', i)
        s = s[:j] + catatan + s[j:]
    if bingkai:
        buka, tutup, label = bingkai
        s = _rep(s, 'data-spasi="true">Berspasi</button>\n        </div>\n', 'data-spasi="true">Berspasi</button>\n        </div>\n'
            f'        <div class="seg" role="group" aria-label="Hiasan aksara" id="g-hias-baris"><button type="button" data-hias="hias" title="Apit tulisan dengan {label}">Bingkai <span class="aks">{buka} {tutup}</span></button></div>\n')
        s = _rep(s, "spasi: false, manual: false", "spasi: false, hias: false, manual: false")
        s = _rep(s, "rapat: L.spasi !== true }));\n", "rapat: L.spasi !== true }));\n"
            f"      if (L.hias && baris.length) {{   // bingkai: {buka} di awal baris pertama, {tutup} di akhir baris terakhir\n"
            "        const a = baris[0], z = baris[baris.length - 1];\n"
            f"        a.runs.length ? (a.runs[0].t = '{buka}' + a.runs[0].t) : a.runs.push({{ t: '{buka}', font: a.dasar }});\n"
            f"        z.runs.length ? (z.runs[z.runs.length - 1].t += '{tutup}') : z.runs.push({{ t: '{tutup}', font: z.dasar }});\n"
            "      }\n")
        s = _rep(s, "tekan($('g-spasi-baris'), 'spasi', L.spasi === true); $('g-spasi-baris').hidden = L.jenis === 'latin';",
            "tekan($('g-spasi-baris'), 'spasi', L.spasi === true); $('g-spasi-baris').hidden = L.jenis === 'latin';\n"
            "    $('g-hias-baris').hidden = L.jenis === 'latin'; for (const b of $('g-hias-baris').children) b.setAttribute('aria-pressed', !!L[b.dataset.hias]);")
        i = s.index("$('g-spasi-baris').addEventListener('click'"); j = s.index('\n', i)
        s = s[:j + 1] + "  $('g-hias-baris').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const L = sel(); L[b.dataset.hias] = !L[b.dataset.hias]; isiPanel(); ubah(); });\n" + s[j + 1:]
    return s
