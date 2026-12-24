# Potongan skrip bersama untuk halaman Kawi: koreksi langsung saat mengetik (ketikan mudah → huruf berdiakritik)
def skrip(pemilih):
    return '''<script>
{
  // Ketikan mudah langsung diganti huruf berdiakritik di kotak tulisan, kursor tetap di tempatnya:
  // aa ii uu → ā ī ū, .t .d .n .s .r .l .m .h → ṭ ḍ ṇ ṣ ṛ ḷ ṁ ḥ, è → é, ə ë → ĕ, dan (ejaan ilmiah) sh → ś
  const TITIK = { t: 'ṭ', d: 'ḍ', n: 'ṇ', s: 'ṣ', r: 'ṛ', l: 'ḷ', m: 'ṁ', h: 'ḥ' };
  const PANJANG = { a: 'ā', i: 'ī', u: 'ū' };
  const besar = (a, r) => (a !== a.toLowerCase() ? r.toUpperCase() : r);
  const ATURAN = [
    [/([aiu])([aiu])$/i, (m, a, b) => (a.toLowerCase() === b.toLowerCase() ? besar(a, PANJANG[a.toLowerCase()]) : m)],
    [/(^|[\\s\\p{L}'"(])\\.([tdnsrlmh])$/iu, (m, a, b) => a + besar(b, TITIK[b.toLowerCase()])],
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
}
</script>''' % repr(pemilih)
