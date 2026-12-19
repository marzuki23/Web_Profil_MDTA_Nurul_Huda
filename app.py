from datetime import datetime
from urllib.parse import quote
from flask import Flask, Response, jsonify, render_template, request, url_for

app = Flask(__name__)

madrasah_data = {
    'nama': 'MDTA Nurul Huda Muarareja',
    'tagline': 'Madrasah Hebat Bermartabat',
    'akreditasi': 'Akreditasi A',
    'tahun_berdiri': '1990',
    'statistik': {
        'santri_laki': 90,
        'santri_perempuan': 120,
        'asatidz_laki': 5,
        'asatidz_perempuan': 8,
    },
    'visi': 'Mencetak generasi muslim unggul, cerdas, berakhlak mulia, dan berwawasan global.',
    'misi': [
        'Menciptakan santri yang Qur’ani dan mampu mengamalkannya dalam kehidupan sehari-hari.',
        'Menciptakan santri yang terampil dalam berbagai kegiatan keagamaan.',
        'Menumbuhkan santri yang berjiwa sosial, peduli, dan bermanfaat bagi masyarakat.',
        'Membentuk santri yang cinta ilmu serta memiliki semangat belajar sepanjang hayat.'
    ],
    'hero_slides': [
        {'src': 'images/hero-slides/slide2.jpg', 'caption': 'Gedung MDTA Nurul Huda Muarareja'},
        {'src': 'images/gallery/2026/kepala-dewan-assatidz-mdta-nurul-huda-muarareja.jpg', 'caption': 'Kepala & Dewan Asatidz MDTA Nurul Huda Muarareja'},
        {'src': 'images/gallery/2026/pembelajaran-santri.jpg', 'caption': 'Suasana Pembelajaran Aktif Santri di Kelas'},
        {'src': 'images/hero-slides/slide1.jpg', 'caption': 'Suasana Ujian & Belajar Santri di Ruang Kelas'},
        {'src': 'images/hero-slides/slide4.jpg', 'caption': 'Haflah Akhirussanah & Wisuda Santri MDTA Nurul Huda'},
        {'src': 'images/gallery/2026/haflah-akhirussanah.jpg', 'caption': 'Kebersamaan Santri pada Haflah Akhirussanah'},
        {'src': 'images/hero-slides/slide5.jpg', 'caption': 'Upacara Hari Santri Nasional MDTA Nurul Huda'},
        {'src': 'images/gallery/2026/porsadin-pekan-olahraga-santri-diniyah.jpg', 'caption': 'Kontingen PORSADIN (Pekan Olahraga Santri Diniyah)'},
        {'src': 'images/hero-slides/slide6.jpg', 'caption': 'Dewan Asatidz pada Haflah Akhirussanah'},
        {'src': 'images/hero-slides/slide3.jpg', 'caption': 'Kegiatan Ziarah Jawa Tengah Bersama Santri & Pengurus'},
    ],
    'programs': [
        {
            'tag': 'Pembinaan Ibadah',
            'title': 'Praktik Ibadah',
            'desc': 'Melatih santri melaksanakan wudhu, sholat, doa, dan ibadah lainnya dengan benar.',
            'image_url': 'programs/ibadah.png'
        },
        {
            'tag': 'Pendidikan Karakter',
            'title': 'Akidah & Akhlak',
            'desc': 'Menanamkan dasar iman dan membentuk akhlak mulia dalam kehidupan sehari-hari.',
            'image_url': 'programs/kajian.jpg'
        },
        {
            'tag': 'Pembelajaran Al-Qur’an',
            'title': 'Tartil & Tahsinul Qur’an',
            'desc': 'Membimbing santri membaca Al-Qur’an dengan benar sesuai tajwid, dan lancar.',
            'image_url': 'programs/tartil.png'
        },
    ],
    'gallery_images': [
        # Sorotan Utama & Prestasi 2026
        {'src': 'gallery/2026/gedung-mdta-nurul-huda-muarareja.jpg', 'alt': 'Gedung MDTA Nurul Huda Muarareja', 'category': 'kegiatan'},
        {'src': 'gallery/2026/pembelajaran-santri.jpg', 'alt': 'Pembelajaran Santri di Kelas', 'category': 'pembelajaran'},
        {'src': 'gallery/2026/kepala-dewan-assatidz-mdta-nurul-huda-muarareja.jpg', 'alt': 'Kepala & Dewan Asatidz MDTA Nurul Huda Muarareja', 'category': 'kelas'},
        {'src': 'gallery/2026/juara-3-tingkat-kota-porsadin-2026.jpg', 'alt': 'Juara 3 Sholawat Putri Tingkat Kota PORSADIN 2026', 'category': 'prestasi', 'portrait': True},
        {'src': 'gallery/2026/haflah-akhirussanah.jpg', 'alt': 'Haflah Akhirussanah MDTA Nurul Huda', 'category': 'kegiatan'},
        {'src': 'gallery/2026/porsadin-pekan-olahraga-santri-diniyah.jpg', 'alt': 'PORSADIN (Pekan Olahraga Santri Diniyah)', 'category': 'prestasi'},
        {'src': 'gallery/2026/uabd-2026.jpg', 'alt': 'Ujian Akhir Bersama Diniyah (UABD) 2026', 'category': 'pembelajaran'},

        # Prestasi & Penghargaan
        {'src': 'gallery/2026/juara-3-pidato-tingkat-kecamatan-porsadin-2026.jpg', 'alt': 'Juara 3 Pidato Tingkat Kecamatan PORSADIN 2026', 'category': 'prestasi', 'portrait': True},
        {'src': 'gallery/2026/juara-3-tingkat-kecamatan-porsadin-2026-2.jpg', 'alt': 'Juara 3 Bulu Tangkis Putra Tingkat Kecamatan PORSADIN 2026', 'category': 'prestasi', 'portrait': True},
        {'src': 'gallery/2026/juara-3-tingkat-kecamatan-porsadin-2026-3.jpg', 'alt': 'Juara 3 Tenis Meja Putra Tingkat Kecamatan PORSADIN 2026', 'category': 'prestasi', 'portrait': True},
        {'src': 'gallery/2026/peringkat-uabd-2026.jpg', 'alt': 'Peringkat UABD 2026', 'category': 'prestasi'},
        {'src': 'gallery/2026/pemberian-peringkat-kelas.jpg', 'alt': 'Pemberian Peringkat Kelas', 'category': 'prestasi'},

        # Pembelajaran & Ibadah
        {'src': 'gallery/2026/praktik-sholat.jpg', 'alt': 'Praktik Sholat Santri', 'category': 'pembelajaran', 'portrait': True},
        {'src': 'gallery/2026/khotmil-qur-an.jpg', 'alt': 'Khotmil Qur’an Santri', 'category': 'pembelajaran'},
        {'src': 'gallery/2026/tahlil-bersama.jpg', 'alt': 'Tahlil Bersama Santri', 'category': 'pembelajaran'},

        # Kelas
        {'src': 'gallery/2026/pramadin-a.jpg', 'alt': 'Santri Pramadin A', 'category': 'kelas'},
        {'src': 'gallery/2026/pramadin-b.jpg', 'alt': 'Santri Pramadin B', 'category': 'kelas'},
        {'src': 'gallery/2026/pramadin-c.jpg', 'alt': 'Santri Pramadin C', 'category': 'kelas'},
        {'src': 'gallery/2026/kelas-1a.jpg', 'alt': 'Santri Kelas 1A', 'category': 'kelas'},
        {'src': 'gallery/2026/kelas-1b.jpg', 'alt': 'Santri Kelas 1B', 'category': 'kelas'},
        {'src': 'gallery/2026/kelas-1c.jpg', 'alt': 'Santri Kelas 1C', 'category': 'kelas'},
        {'src': 'gallery/2026/kelas-2.jpg', 'alt': 'Santri Kelas 2', 'category': 'kelas'},
        {'src': 'gallery/2026/kelas-3.jpg', 'alt': 'Santri Kelas 3', 'category': 'kelas'},
        {'src': 'gallery/2026/kelas-4.jpg', 'alt': 'Santri Kelas 4', 'category': 'kelas'},

        # Kegiatan, Penampilan & Hari Besar
        {'src': 'gallery/2026/haflah-akhirussanah-2.jpg', 'alt': 'Haflah Akhirussanah (Dokumentasi 2)', 'category': 'kegiatan'},
        {'src': 'gallery/2026/penampilan-pawai-taaruf-2025-2026.jpg', 'alt': 'Penampilan Pawai Ta’aruf Tahun Ajaran 2025–2026', 'category': 'kegiatan', 'portrait': True},
        {'src': 'gallery/2026/penampilan-santri.jpg', 'alt': 'Penampilan Santri', 'category': 'kegiatan'},
        {'src': 'gallery/2026/penampilan-santri-kelas.jpg', 'alt': 'Penampilan Santri Kelas', 'category': 'kegiatan'},
        {'src': 'gallery/2026/peringatan-hari-santri-2026.jpg', 'alt': 'Peringatan Hari Santri 2026', 'category': 'kegiatan', 'portrait': True},
        {'src': 'gallery/2026/upacara-hari-santri.jpg', 'alt': 'Upacara Hari Santri Nasional', 'category': 'kegiatan'},
        {'src': 'gallery/2026/kkn-mahasiswi-universitas-alma-ata.jpg', 'alt': 'KKN Mahasiswi Universitas Alma Ata', 'category': 'kegiatan'},

        # Dokumentasi Arsip (Foto 1 - 18)
        {'src': 'gallery/foto11.jpg', 'alt': 'Santri Belajar Di Kelas', 'category': 'pembelajaran'},
        {'src': 'gallery/foto1.jpeg', 'alt': 'Santri Mengikuti Ujian Akhir Madrasah', 'category': 'pembelajaran'},
        {'src': 'gallery/foto2.jpg', 'alt': 'Kegiatan PERSADA (Perkemahan Santri Diniyah)', 'category': 'kegiatan'},
        {'src': 'gallery/foto3.jpg', 'alt': 'Ziarah Jawa Tengah Bersama Santriwan dan Santriwati', 'category': 'kegiatan'},
        {'src': 'gallery/foto4.jpg', 'alt': 'Juara Kegiatan PORSADIN (Pekan Olahraga dan Seni Antar Diniyah) Tingkat Kecamatan', 'category': 'prestasi'},
        {'src': 'gallery/foto5.jpg', 'alt': 'Juara Kegiatan PORSADIN (Pekan Olahraga dan Seni Antar Diniyah) Tingkat Kecamatan', 'category': 'prestasi'},
        {'src': 'gallery/foto6.jpg', 'alt': 'Pawai Ta’aruf Santri', 'category': 'kegiatan'},
        {'src': 'gallery/foto9.jpg', 'alt': 'Haflah Akhirussanah Penampilan Santri', 'category': 'kegiatan'},
        {'src': 'gallery/foto7.jpg', 'alt': 'Pembagian Kenang-Kenangan Santri Kelas 4', 'category': 'pembelajaran'},
        {'src': 'gallery/foto8.jpg', 'alt': 'Pembagian Ta’jil Pada Bulan Ramadhan', 'category': 'kegiatan'},
        {'src': 'gallery/foto14.jpg', 'alt': 'Maulid Nabi Muhammad SAW', 'category': 'kegiatan'},
        {'src': 'gallery/foto12.jpg', 'alt': 'Santri Kelas 4', 'category': 'kelas'},
        {'src': 'gallery/foto13.jpg', 'alt': 'Penyerahan Ijazah Santri Kelas 4', 'category': 'pembelajaran'},
        {'src': 'gallery/foto16.jpg', 'alt': 'Piala PORSADIN', 'category': 'prestasi'},
        {'src': 'gallery/foto17.jpg', 'alt': 'Dewan Assatidz', 'category': 'kelas'},
        {'src': 'gallery/foto18.jpg', 'alt': 'Kunjungan Tim Monitoring UABD (Dinas Pendidikan Kota Tegal, DPRD Kota Tegal, FKDT Kota Tegal)', 'category': 'pembelajaran'},
    ],
    # Data khusus untuk halaman PSDB (sesuai brosur resmi 2027/2028)
    'psdb_info': {
        'title': 'Penerimaan Santri Didik Baru',
        'tahun_ajaran': '2027/2028',
        'subtitle': 'Madrasah Pilihan, Masa Depan Gemilang — Bergabunglah bersama keluarga besar MDTA Nurul Huda Muarareja!',
        'description': 'Kami membuka kesempatan bagi calon santri untuk menempuh pendidikan diniyah berkualitas dengan kurikulum terpadu, bimbingan Dewan Asatidz berpengalaman, dan lingkungan Islami yang kondusif.',
        'image': 'brosur-psdb.jpg',
        'form_url': 'https://docs.google.com/forms/d/e/1FAIpQLSdBahTGcrinfFWTGfTu5qVyheEcjawLrUbeAN4y2VFzehmxUA/viewform?usp=dialog',
        'contact_person': 'Panitia PSDB',
        'whatsapp_number': '6282323939692',
        'whatsapp_message': 'Assalamualaikum, saya ingin mendaftar Penerimaan Santri Didik Baru (PSDB 2027/2028) di MDTA Nurul Huda Muarareja. Mohon informasinya.',
        'gelombang': [
            {'nama': 'Gelombang 1', 'waktu': 'Februari – Maret 2027'},
            {'nama': 'Gelombang 2', 'waktu': 'April – Mei 2027'},
        ],
        'persyaratan': [
            'Mengisi Formulir Pendaftaran',
            'Fotokopi Akta Kelahiran',
            'Fotokopi Kartu Keluarga (KK)',
            'Membayar Biaya Pendaftaran',
        ],
        'biaya': [
            {'item': 'Biaya Pendaftaran', 'nominal': 'Rp 70.000'},
            {'item': 'SPP 1 Bulan', 'nominal': 'Rp 30.000'},
            {'item': 'Buku Iqro', 'nominal': 'Rp 15.000'},
            {'item': 'Juz ’Amma', 'nominal': 'Rp 15.000'},
            {'item': 'Buku Prestasi', 'nominal': 'Rp 20.000'},
            {'item': 'Uang Gedung', 'nominal': 'Rp 200.000'},
        ],
        'total_biaya': 'Rp 350.000',
        'catatan_biaya': 'Catatan: Jika biaya belum lunas, hanya mendapatkan SPP 1 bulan.',
        'catatan_seragam': 'Seragam beli sendiri pada Bapak Suhirto (0882-3233-8955).',
        'fasilitas': [
            'Gedung milik sendiri',
            'Ruang kelas nyaman',
            'Tempat parkir yang luas',
            'Fasilitas sanitasi bersih dan layak',
        ],
        'faq': [
            {
                'q': 'Kapan jadwal pendaftaran PSDB Tahun Ajaran 2027/2028 dibuka?',
                'a': 'Pendaftaran dibuka dalam dua gelombang: Gelombang 1 pada Februari – Maret 2027 dan Gelombang 2 pada April – Mei 2027.'
            },
            {
                'q': 'Berapa total biaya pendaftaran dan apa saja yang didapatkan?',
                'a': 'Total biaya pendaftaran adalah Rp 350.000 yang sudah mencakup Biaya Pendaftaran (Rp 70.000), SPP 1 bulan (Rp 30.000), Buku Iqro (Rp 15.000), Juz ’Amma (Rp 15.000), Buku Prestasi (Rp 20.000), dan Uang Gedung (Rp 200.000). Catatan: jika biaya belum lunas, santri hanya mendapatkan SPP 1 bulan.'
            },
            {
                'q': 'Bagaimana cara pembelian seragam santri?',
                'a': 'Seragam santri dibeli secara terpisah pada Bapak Suhirto di nomor 0882-3233-8955.'
            },
            {
                'q': 'Apakah jadwal belajar mengganggu sekolah pagi (SD/MI)?',
                'a': 'Tidak. Kegiatan belajar mengajar MDTA Nurul Huda dilaksanakan pada sore hari setiap Senin – Sabtu pukul 15.00 – 17.00 WIB, sehingga tidak berbenturan dengan sekolah formal pagi.'
            },
            {
                'q': 'Bagaimana alur pendaftaran online maupun langsung di madrasah?',
                'a': 'Calon wali santri dapat langsung mengisi Formulir Pendaftaran Online (Google Form) melalui tombol di halaman ini, lalu melakukan konfirmasi ke Panitia PSDB via WhatsApp (+62 823-2393-9692) atau datang langsung ke Jl. Brawijaya No. 168 Muarareja dengan membawa fotokopi KK dan Akta Kelahiran.'
            },
        ],
    },
    'berita': [
        {
            'kategori': 'Pengumuman',
            'tanggal': 'PSDB 2027/2028',
            'judul': 'Penerimaan Santri Didik Baru Tahun Ajaran 2027/2028 Resmi Dibuka',
            'ringkasan': 'Pendaftaran santri baru dibuka dalam 2 gelombang (Februari – Mei 2027) dengan fasilitas gedung milik sendiri dan formulir pendaftaran online.',
            'gambar': 'images/brosur-psdb.jpg',
            'tautan_endpoint': 'psdb',
            'tautan_label': 'Lihat Info & Biaya PSDB',
            'portrait': False,
        },
        {
            'kategori': 'Prestasi',
            'tanggal': 'PORSADIN IX 2026',
            'judul': 'Santri MDTA Nurul Huda Raih Prestasi Tingkat Kota & Kecamatan',
            'ringkasan': 'Meraih Juara 3 Sholawat Putri Tingkat Kota Tegal, serta Juara 3 Pidato Bahasa Indonesia, Bulu Tangkis Putra, dan Tenis Meja Putra Tingkat Kecamatan.',
            'gambar': 'images/gallery/2026/juara-3-tingkat-kota-porsadin-2026.jpg',
            'tautan_endpoint': 'gallery',
            'tautan_label': 'Lihat Galeri Prestasi',
            'portrait': True,
        },
        {
            'kategori': 'Akademik',
            'tanggal': 'UABD & Haflah 2026',
            'judul': 'Sukses Pelaksanaan UABD 2026 & Apresiasi Santri Berprestasi',
            'ringkasan': 'Santri kelas akhir mengikuti Ujian Akhir Bersama Diniyah (UABD) 2026 dan penyerahan penghargaan peringkat kelas pada Haflah Akhirussanah.',
            'gambar': 'images/gallery/2026/peringkat-uabd-2026.jpg',
            'tautan_endpoint': 'gallery',
            'tautan_label': 'Lihat Dokumentasi',
            'portrait': False,
        },
    ],
    'contact_info_data': {
        'address': 'Jl. Brawijaya No. 168, Muarareja, Kota Tegal, Jawa Tengah, Indonesia',
        'phone': '+62 823-1393-1437',
        'email': 'mdtanurulhudamuarareja@gmail.com',
        'hours': 'Senin - Sabtu, 15:00 - 17:00',
        'instagram_url': 'https://www.instagram.com/mdtanurulhudamj?igsh=eHpvY21laXRtOXM=',
        'tiktok_url': 'https://www.tiktok.com/@mdtanurulhudamj?_r=1&_d=ea06dm7lmh1bed&sec_uid=MS4wLjABAAAAgRNMDDVSpzJFQyH5cIn6nOv3jW-kAyNwrexQMD_G61_InQLiqCQEU5L9dAKihKPE&share_author_id=7591412943016379413&sharer_language=id&source=h5_t&u_code=f1992eil99230b&timestamp=1775903554&user_id=7591412943016379413&sec_user_id=MS4wLjABAAAAgRNMDDVSpzJFQyH5cIn6nOv3jW-kAyNwrexQMD_G61_InQLiqCQEU5L9dAKihKPE&item_author_type=1&utm_source=copy&utm_campaign=client_share&utm_medium=android&share_iid=7627314675298486037&share_link_id=6607eb49-54df-46f8-9a15-d02be0a679e5&share_app_id=1180&ugbiz_name=ACCOUNT&ug_btm=b8727%2Cb7360&social_share_type=5&enable_checksum=1',
        'youtube_url': 'https://youtube.com/@mdtanurulhudamuarareja?si=lSsCQ0-W2NHUY-7z',
        'google_maps_embed_url': 'https://www.google.com/maps/embed?pb=!4v1757684514102!6m8!1m7!1sZxB6jrXqgoKzA31o7zCVZg!2m2!1d-6.847288180137246!2d109.1093265261672!3f336!4f0!5f0.7820865974627469'
    }
}

# Hitung otomatis total dan persentase statistik santri & dewan asatidz
_stats = madrasah_data['statistik']
_stats['total_santri'] = _stats['santri_laki'] + _stats['santri_perempuan']
_stats['santri_laki_pct'] = round((_stats['santri_laki'] / _stats['total_santri']) * 100) if _stats['total_santri'] else 0
_stats['santri_perempuan_pct'] = 100 - _stats['santri_laki_pct'] if _stats['total_santri'] else 0

_stats['total_asatidz'] = _stats['asatidz_laki'] + _stats['asatidz_perempuan']
_stats['asatidz_laki_pct'] = round((_stats['asatidz_laki'] / _stats['total_asatidz']) * 100) if _stats['total_asatidz'] else 0
_stats['asatidz_perempuan_pct'] = 100 - _stats['asatidz_laki_pct'] if _stats['total_asatidz'] else 0

@app.context_processor
def inject_globals():
    return {
        'current_year': datetime.now().year,
        'madrasah': madrasah_data,
    }


@app.route('/')
def home():
    """Halaman Beranda"""
    return render_template('index.html', data=madrasah_data)


@app.route('/about')
def about():
    """Halaman Tentang Kami"""
    return render_template('about.html', data=madrasah_data)


@app.route('/programs')
def programs():
    """Halaman Program Unggulan"""
    return render_template('programs.html', data=madrasah_data)


@app.route('/gallery')
def gallery():
    """Halaman Galeri"""
    return render_template('gallery.html', data=madrasah_data)


@app.route('/psdb')
def psdb():
    """Halaman Penerimaan Santri Didik Baru"""
    return render_template('psdb.html', data=madrasah_data)


@app.route('/contact')
def contact():
    """Halaman Kontak"""
    return render_template('contact.html', data=madrasah_data)


def build_chatbot_reply(user_message: str) -> dict:
    """Asisten virtual berbasis data resmi madrasah_data (tanpa API eksternal)."""
    raw = (user_message or '').strip()
    q = raw.lower()

    psdb = madrasah_data['psdb_info']
    contact = madrasah_data['contact_info_data']
    stats = madrasah_data['statistik']
    wa_base = f"https://wa.me/{psdb['whatsapp_number']}"

    def wa_link(text: str, label: str = 'Chat WhatsApp Panitia') -> dict:
        return {
            'label': label,
            'href': f"{wa_base}?text={quote(text)}",
            'external': True,
            'variant': 'whatsapp',
        }

    default_chips = [
        'Biaya PSDB',
        'Syarat Daftar',
        'Jadwal Belajar',
        'Jumlah Santri',
        'Alamat & Lokasi',
    ]

    if not q:
        return {
            'reply': 'Silakan ketik pertanyaan Anda atau pilih salah satu topik cepat di bawah ini.',
            'links': [],
            'quick_replies': default_chips,
        }

    # Salam pembuka
    if any(w in q for w in ['assalam', 'salam', 'halo', 'hallo', 'hai', 'hei', 'selamat pagi', 'selamat siang', 'selamat sore', 'selamat malam', 'permisi']):
        return {
            'reply': (
                f"Wa’alaikumussalam warahmatullahi wabarakatuh! 👋\n\n"
                f"Selamat datang di **{madrasah_data['nama']}** ({madrasah_data['akreditasi']}). "
                f"Ada yang bisa saya bantu terkait pendaftaran PSDB {psdb['tahun_ajaran']}, biaya, jadwal belajar, program, atau lokasi madrasah?"
            ),
            'links': [],
            'quick_replies': default_chips,
        }

    # Terima kasih
    if any(w in q for w in ['terima kasih', 'makasih', 'thanks', 'syukron', 'matur nuwun']):
        return {
            'reply': (
                "Sama-sama, semoga informasinya bermanfaat! 😊 "
                "Jika masih ada pertanyaan lain atau ingin mendaftarkan putra-putri Anda, silakan tanyakan kapan saja."
            ),
            'links': [
                wa_link(psdb['whatsapp_message'], f"Hubungi {psdb['contact_person']} (WA)"),
            ],
            'quick_replies': [f"Info PSDB {psdb['tahun_ajaran']}", 'Program Unggulan', 'Alamat & Lokasi'],
        }

    # Seragam
    if any(w in q for w in ['seragam', 'baju', 'suhirto']):
        return {
            'reply': (
                f"Untuk informasi **seragam santri**:\n"
                f"• {psdb['catatan_seragam']}\n\n"
                f"Jika ingin menanyakan detail ukuran atau kelengkapan pendaftaran lainnya, silakan hubungi panitia PSDB."
            ),
            'links': [
                {'label': 'Lihat Halaman PSDB', 'href': url_for('psdb'), 'external': False},
                wa_link('Assalamualaikum, saya ingin menanyakan info seragam santri MDTA Nurul Huda.', 'Tanya Panitia via WA'),
            ],
            'quick_replies': ['Biaya PSDB', 'Syarat Daftar', 'Jadwal Pendaftaran'],
        }

    # Biaya / SPP / Uang Gedung
    if any(w in q for w in ['biaya', 'bayar', 'spp', 'uang gedung', 'iqro', 'juz', 'jus', 'harga', 'tarif', 'berapa', 'total']):
        rincian = '\n'.join(f"• {b['item']}: **{b['nominal']}**" for b in psdb['biaya'])
        return {
            'reply': (
                f"Berikut rincian resmi **Biaya Pendaftaran PSDB {psdb['tahun_ajaran']}**:\n"
                f"{rincian}\n"
                f"───────────────\n"
                f"**Total Biaya Pendaftaran: {psdb['total_biaya']}**\n\n"
                f"{psdb['catatan_biaya']}\n"
                f"Seragam: {psdb['catatan_seragam']}"
            ),
            'links': [
                {'label': 'Isi Formulir Online', 'href': psdb['form_url'], 'external': True},
                wa_link(psdb['whatsapp_message'], f"Daftar via WA ({psdb['contact_person']})"),
            ],
            'quick_replies': ['Syarat Daftar', 'Jadwal Pendaftaran', 'Fasilitas Madrasah'],
        }

    # Syarat pendaftaran
    if any(w in q for w in ['syarat', 'persyaratan', 'berkas', 'dokumen', 'kk', 'akta', 'formulir']):
        syarat_list = '\n'.join(f"• {s}" for s in psdb['persyaratan'])
        return {
            'reply': (
                f"**Persyaratan Pendaftaran Santri Baru ({psdb['tahun_ajaran']}):**\n"
                f"{syarat_list}\n\n"
                f"Anda dapat langsung mengisi **Formulir Pendaftaran Online** atau konfirmasi via WhatsApp ({psdb['contact_person']})."
            ),
            'links': [
                {'label': 'Isi Formulir Online', 'href': psdb['form_url'], 'external': True},
                wa_link(psdb['whatsapp_message'], f"Daftar via WA ({psdb['contact_person']})"),
            ],
            'quick_replies': ['Biaya PSDB', 'Jadwal Pendaftaran', 'Alamat & Lokasi'],
        }

    # Jadwal gelombang / PSDB / cara daftar
    if any(w in q for w in ['psdb', 'ppdb', 'daftar', 'pendaftaran', 'gelombang', 'masuk', 'santri baru']):
        gelombang_list = '\n'.join(f"• **{g['nama']}**: {g['waktu']}" for g in psdb['gelombang'])
        return {
            'reply': (
                f"**Penerimaan Santri Didik Baru (PSDB) {psdb['tahun_ajaran']}** telah dibuka! 🎉\n\n"
                f"**Jadwal Pendaftaran:**\n{gelombang_list}\n\n"
                f"**Total Biaya:** {psdb['total_biaya']} (sudah termasuk pendaftaran, SPP bulan pertama, Buku Iqro, Juz ’Amma, Buku Prestasi, dan uang gedung).\n"
                f"**Narahubung:** {psdb['contact_person']} (+62 823-2393-9692)."
            ),
            'links': [
                {'label': 'Isi Formulir Online', 'href': psdb['form_url'], 'external': True},
                wa_link(psdb['whatsapp_message'], 'Daftar via WA'),
                {'label': 'Lihat Brosur PSDB', 'href': url_for('psdb'), 'external': False},
            ],
            'quick_replies': ['Biaya PSDB', 'Syarat Daftar', 'Jam Belajar'],
        }

    # Jam belajar / jadwal operasional
    if any(w in q for w in ['jam', 'jadwal', 'hari', 'waktu', 'buka', 'operasional', 'masuk jam', 'pulang']):
        return {
            'reply': (
                f"**Jadwal Pembelajaran & Jam Operasional:**\n"
                f"• Hari: **Senin – Sabtu**\n"
                f"• Waktu: **15.00 – 17.00 WIB** (pembelajaran sore)\n"
                f"• Tempat: {contact['address']}"
            ),
            'links': [
                {'label': 'Lihat Program Belajar', 'href': url_for('programs'), 'external': False},
            ],
            'quick_replies': ['Program Unggulan', 'Biaya PSDB', 'Alamat & Lokasi'],
        }

    # Jumlah santri & dewan asatidz
    if any(w in q for w in ['santri', 'murid', 'siswa', 'jumlah', 'guru', 'ustadz', 'ustadzah', 'asatidz', 'assatidz', 'pengajar', 'data']):
        return {
            'reply': (
                f"**Data Santri Aktif & Dewan Asatidz MDTA Nurul Huda:**\n"
                f"• **Total Santri Aktif:** {stats['total_santri']} santri "
                f"(Santriwan: {stats['santri_laki']} · Santriwati: {stats['santri_perempuan']})\n"
                f"• **Total Dewan Asatidz:** {stats['total_asatidz']} pengajar "
                f"(Ustadz: {stats['asatidz_laki']} · Ustadzah: {stats['asatidz_perempuan']})\n\n"
                f"Pembelajaran terbagi dari jenjang Pramadin (A, B, C) hingga Kelas 1–4."
            ),
            'links': [
                {'label': 'Lihat Profil Lengkap', 'href': url_for('about'), 'external': False},
                {'label': 'Lihat Galeri Kelas', 'href': url_for('gallery'), 'external': False},
            ],
            'quick_replies': ['Program Unggulan', 'Biaya PSDB', 'Fasilitas Madrasah'],
        }

    # Program & kurikulum
    if any(w in q for w in ['program', 'kurikulum', 'pelajaran', 'belajar apa', 'materi', 'ngaji', 'quran', 'qur\'an', 'tartil', 'ibadah', 'sholat', 'akhlak', 'akidah']):
        prog_list = '\n'.join(f"• **{p['title']}**: {p['desc']}" for p in madrasah_data['programs'])
        return {
            'reply': (
                f"**Program Unggulan MDTA Nurul Huda Muarareja:**\n"
                f"{prog_list}\n\n"
                f"Selain pembelajaran kelas, santri juga aktif dalam praktik sholat, Khotmil Qur’an, Tahlil bersama, serta lomba PORSADIN & PERSADA."
            ),
            'links': [
                {'label': 'Detail Program Unggulan', 'href': url_for('programs'), 'external': False},
                {'label': 'Lihat Galeri Kegiatan', 'href': url_for('gallery'), 'external': False},
            ],
            'quick_replies': ['Jam Belajar', 'Biaya PSDB', 'Jumlah Santri'],
        }

    # Fasilitas
    if any(w in q for w in ['fasilitas', 'gedung', 'kelas', 'parkir', 'ruang']):
        fas_list = '\n'.join(f"• {f}" for f in psdb['fasilitas'])
        return {
            'reply': (
                f"**Fasilitas MDTA Nurul Huda Muarareja:**\n"
                f"{fas_list}\n\n"
                f"Semua dirancang untuk menciptakan suasana belajar yang aman, bersih, dan kondusif bagi santri."
            ),
            'links': [
                {'label': 'Lihat Galeri Madrasah', 'href': url_for('gallery'), 'external': False},
            ],
            'quick_replies': ['Alamat & Lokasi', 'Biaya PSDB', 'Program Unggulan'],
        }

    # Alamat, lokasi & maps
    if any(w in q for w in ['alamat', 'lokasi', 'dimana', 'di mana', 'maps', 'peta', 'tempat', 'tegal', 'muarareja', 'brawijaya']):
        return {
            'reply': (
                f"**Alamat MDTA Nurul Huda Muarareja:**\n"
                f"📍 {contact['address']}\n"
                f"🕒 Jam Operasional: {contact['hours']} WIB\n\n"
                f"Anda dapat melihat peta lokasi interaktif langsung di halaman Kontak."
            ),
            'links': [
                {'label': 'Buka Peta & Kontak', 'href': url_for('contact'), 'external': False},
            ],
            'quick_replies': ['Kontak & WA', 'Jam Belajar', f"Info PSDB {psdb['tahun_ajaran']}"],
        }

    # Kontak, WA, telepon, email, sosmed
    if any(w in q for w in ['kontak', 'hubungi', 'wa', 'whatsapp', 'telepon', 'telp', 'hp', 'nomor', 'email', 'ig', 'instagram', 'tiktok', 'youtube', 'sosmed', 'media sosial']):
        return {
            'reply': (
                f"**Kontak Resmi MDTA Nurul Huda Muarareja:**\n"
                f"• Panitia PSDB ({psdb['contact_person']}): **+62 823-2393-9692** (WhatsApp)\n"
                f"• Telepon Madrasah: **{contact['phone']}**\n"
                f"• Email: **{contact['email']}**\n"
                f"• Media Sosial: **@mdtanurulhudamj** (Instagram & TikTok)"
            ),
            'links': [
                wa_link(psdb['whatsapp_message'], f"Chat WA {psdb['contact_person']}"),
                {'label': 'Halaman Kontak', 'href': url_for('contact'), 'external': False},
            ],
            'quick_replies': ['Alamat & Lokasi', 'Biaya PSDB', 'Jam Belajar'],
        }

    # Profil, akreditasi, sejarah, visi & misi
    if any(w in q for w in ['profil', 'tentang', 'sejarah', 'berdiri', 'akreditasi', 'visi', 'misi', 'prestasi', 'porsadin']):
        return {
            'reply': (
                f"**Profil Singkat {madrasah_data['nama']}:**\n"
                f"• Status: **{madrasah_data['akreditasi']}** · Berdiri sejak **{madrasah_data['tahun_berdiri']}**\n"
                f"• Visi: *{madrasah_data['visi']}*\n"
                f"• Prestasi Terbaru 2026: Juara 3 Sholawat Putri Tingkat Kota PORSADIN, serta Juara 3 Pidato, Bulu Tangkis, dan Tenis Meja Tingkat Kecamatan."
            ),
            'links': [
                {'label': 'Baca Tentang Kami', 'href': url_for('about'), 'external': False},
                {'label': 'Lihat Galeri Prestasi', 'href': url_for('gallery'), 'external': False},
            ],
            'quick_replies': ['Jumlah Santri', 'Program Unggulan', f"Info PSDB {psdb['tahun_ajaran']}"],
        }

    # Fallback cerdas dengan handoff langsung ke WhatsApp
    return {
        'reply': (
            "Maaf, saya belum menemukan jawaban spesifik untuk pertanyaan tersebut di data profil website.\n\n"
            f"Anda dapat memilih salah satu topik di bawah ini, atau langsung tanyakan ke panitia kami (**{psdb['contact_person']}**) melalui WhatsApp agar dibantu secara langsung."
        ),
        'links': [
            wa_link(f"Assalamualaikum, saya ingin bertanya tentang MDTA Nurul Huda: {raw}", f"Tanyakan via WA ({psdb['contact_person']})"),
            {'label': 'Buka Halaman Kontak', 'href': url_for('contact'), 'external': False},
        ],
        'quick_replies': default_chips,
    }


@app.route('/api/chat', methods=['POST'])
def api_chat():
    """Endpoint JSON untuk Asisten Virtual MDTA Nurul Huda."""
    payload = request.get_json(silent=True) or {}
    message = payload.get('message', '')
    return jsonify(build_chatbot_reply(message))


@app.route('/robots.txt')
def robots_txt():
    """File robots.txt dinamis untuk mesin pencari"""
    base_url = request.url_root.rstrip('/')
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /api/\n\n"
        f"Sitemap: {base_url}/sitemap.xml\n"
    )
    return Response(content, mimetype='text/plain')


@app.route('/sitemap.xml')
def sitemap_xml():
    """File sitemap.xml dinamis untuk pengindeksan Google"""
    base_url = request.url_root.rstrip('/')
    today = datetime.now().strftime('%Y-%m-%d')
    pages = [
        ('/', '1.0', 'weekly'),
        ('/about', '0.8', 'monthly'),
        ('/programs', '0.8', 'monthly'),
        ('/gallery', '0.8', 'weekly'),
        ('/psdb', '0.9', 'weekly'),
        ('/contact', '0.7', 'monthly'),
    ]
    urls = '\n'.join(
        f"  <url>\n"
        f"    <loc>{base_url}{path}</loc>\n"
        f"    <lastmod>{today}</lastmod>\n"
        f"    <changefreq>{freq}</changefreq>\n"
        f"    <priority>{prio}</priority>\n"
        f"  </url>"
        for path, prio, freq in pages
    )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f'{urls}\n'
        '</urlset>\n'
    )
    return Response(xml, mimetype='application/xml')


@app.errorhandler(404)
def page_not_found(error):
    """Halaman Error 404 Custom"""
    return render_template('404.html', data=madrasah_data), 404


if __name__ == '__main__':
    app.run(debug=True)