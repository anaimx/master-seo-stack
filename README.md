# Ana SEO

Entrypoint arahan untuk memilih skill SEO yang sudah ada, menyatukan intake dan menjaga batas bukti/izin. Tiada executable router, crawler, service, database, scheduler, provider adapter atau publisher dibundel.

## Apa yang ada

- [Skill entrypoint](ana-seo/SKILL.md): intake, continuity, pemilik kontrak dan completion criteria.
- [Routing](ana-seo/references/routing.md): fungsi specialist yang dikekalkan dan cleanup overlap tanpa menyalin workflow.
- [Sources dan disposition](ana-seo/references/sources.md): inventory/attribution, diurus berasingan daripada entrypoint.
- [Lima dummy exercises](examples/README.md): supplied artifacts, prompt dan hasil/tindakan yang perlu diperiksa secara behavior.
- [LICENSE](LICENSE): original authored files sahaja. External dependencies mengekalkan lesen/terms sendiri.

## Boundary included dan external

Search Suite/Raichu templates, native `seo-*` specialists serta skill lain dalam routing ialah **external dependencies**, bukan salinan yang dihantar dalam repo ini. Read `skill://search-delivery-runbook` untuk template canonical dan `skill://teknik-raichu` untuk delivery. Kontrak credential/provider/browser dimiliki `skill://seo/references/omp-integrations.md` dan polisi native Windows sesi semasa, bukan repo ini. Loading bukan izin untuk network, paid query atau perubahan site.

Ini additive consolidation: repeated intake/evidence/permissions mempunyai pemilik yang jelas; specialist function dikekalkan melalui route. Tiada installed skill dipadam/retire/overwrite, tiada upstream product adoption, dan tiada dakwaan audit seluruh skill ecosystem selesai. Pemeriksaan nama tepat `ana-seo` pada 2026-12-03 tidak menemui folder itu dalam tiga root di bawah; semak semula jika environment berubah.

## Guna dalam native Windows OMP, tanpa install

Jalankan daripada terminal native, bukan andaian ACP mewarisi config/MCP. OMP v19.4.1 `--help` menyenaraikan `@file`, `--config`, `--no-session`, `--no-prewalk` dan skill commands; `omp config` mendedahkan `skills.customDirectories`. Semak versi sendiri jika berbeza. Arahan di bawah tidak memasang skill global atau mengubah config kekal.

### Explicit file loading, tidak bergantung discovery

Dalam PowerShell pada package checkout:

```powershell
$repo = (Get-Location).Path
omp --no-session --no-prewalk "@$repo/ana-seo/SKILL.md" "Gunakan ana-seo. Baca references/routing.md relatif kepada fail skill ini. Sediakan jawapan offline daripada examples/01-audit.json sahaja, tiada network atau perubahan site."
```

`@file` membekalkan arahan entrypoint secara eksplisit; dependency `skill://...` masih perlu resolve daripada installed roots. Ia tidak mendaftarkan nama `/skill:ana-seo`.

### Session-local discovery dan named invocation

Dari package checkout yang sama, buat overlay sementara dan buang selepas sesi:

```powershell
$repo = (Get-Location).Path.Replace('\', '/')
$overlay = Join-Path ([System.IO.Path]::GetTempPath()) ("ana-seo-" + [guid]::NewGuid().ToString('N') + '.yml')
$quotedRepo = "'" + $repo.Replace("'", "''") + "'"
try {
    @('skills:', '  customDirectories:', "    - $quotedRepo") | Set-Content -LiteralPath $overlay -Encoding utf8
    omp config get skills.customDirectories --config $overlay --json
    omp --config $overlay --no-session --no-prewalk
} finally {
    Remove-Item -LiteralPath $overlay -ErrorAction SilentlyContinue
}
```

Untuk discovery automatik, beri tugasan SEO tanpa menyebut nama skill dan semak action receipt menunjukkan bacaan `skill://ana-seo`. Untuk explicit invocation, guna `/skill:ana-seo <tugasan>` dalam sesi itu; native event `customType: skill-prompt` membuktikan body dimuatkan. Jangan gunakan `--no-skills`, yang mematikan loading, atau filter `--skills ana-seo` yang boleh menyembunyikan external specialists. Jangan guna profile baru sebagai fallback credential.

Known skill roots untuk dependency pada workstation ini:

- `C:/Users/ahmad/.omp/agent/skills`
- `C:/Users/ahmad/.omp/agent/managed-skills`
- `C:/Users/ahmad/.agents/skills`

Jika route tidak resolve, laporkan exact skill/path missing. Jangan scan seluruh home, install upstream bundle, salin credentials atau ubah global stores. Explicit source loading ialah pilihan bila discovery belum tersedia, bukan pengganti permission/capability yang hilang.

**Bukti verification:** independent verifier menggunakan OMP `9router/cx/gpt-6.1-sol`, effort `high`, pada native Windows v19.4.1. Overlay `customDirectories` yang menunjuk repo parent `ana-seo` berjaya untuk discovery tanpa menamakan skill dan explicit `/skill:ana-seo`; tujuh invocations termasuk lima dummy scenario groups selesai exit 0. Semua 70 observed tool actions ialah local reads sahaja. Lihat [reproduction dan loader evidence](verification/outputs/reproduction.md), actual answers serta action/model receipts dalam folder yang sama. Percubaan awal subcommand `omp read` tidak resolve skill, tetapi bukan laluan session loader yang diuji. Bukti ini terhad kepada supplied artifacts dan dependency lokal, bukan global installation, live provider health, crawl sebenar atau hasil SEO.

## Review dan perubahan

Untuk mengubah arahan, baca `skill://writing-great-skills` dan `skill://search-suite-change-control`; gunakan `skill://search-delivery-runbook` bagi plan/change/report projek sebenar. Sahkan local links, external skill resolution dan output exercises selepas edit. Content dalam fixtures sengaja dummy, termasuk angka, nama, lokasi dan captures; bukan benchmark atau hasil SEO sebenar. Tests native dependency/sandbox tidak perlu dijalankan untuk perubahan arahan ini.
