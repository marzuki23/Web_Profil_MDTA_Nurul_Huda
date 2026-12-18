from datetime import datetime
import os
from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET_KEY', 'mdta-nurul-huda-muarareja-secret')

madrasah_data = {
    'nama': 'MDTA Nurul Huda Muarareja',
    'tagline': 'Madrasah Hebat Bermartabat',
    'akreditasi': 'Akreditasi A',
    'tahun_berdiri': '1990',
    'visi': 'Mencetak generasi muslim unggul, cerdas, berakhlak mulia, dan berwawasan global.',
    'misi': [
        'Menciptakan santri yang Qur’ani dan mampu mengamalkannya dalam kehidupan sehari-hari.',
        'Menciptakan santri yang terampil dalam berbagai kegiatan keagamaan.',
        'Menumbuhkan santri yang berjiwa sosial, peduli, dan bermanfaat bagi masyarakat.',
        'Membentuk santri yang cinta ilmu serta memiliki semangat belajar sepanjang hayat.'
    ],
    'hero_slides': [
        {'src': 'images/hero-slides/slide4.jpg', 'caption': 'Haflah Akhirussanah & Wisuda Santri MDTA Nurul Huda'},
        {'src': 'images/hero-slides/slide5.jpg', 'caption': 'Keluarga Besar Santri & Dewan Asatidz MDTA Nurul Huda'},
        {'src': 'images/hero-slides/slide1.jpg', 'caption': 'Suasana Pembelajaran Aktif & Ujian Santri di Kelas'},
        {'src': 'images/hero-slides/slide6.jpg', 'caption': 'Dewan Asatidz & Ustadzah MDTA Nurul Huda Muarareja'},
        {'src': 'images/hero-slides/slide2.jpg', 'caption': 'Lingkungan Madrasah — Jl. Brawijaya No. 168, Muarareja'},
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
        {'src': 'gallery/foto11.jpg', 'alt': 'Santri Belajar Di Kelas', 'category': 'pembelajaran'},
        {'src': 'gallery/foto1.jpeg', 'alt': 'Santri Mengikuti Ujian Akhir Madrasah', 'category': 'pembelajaran'},
        {'src': 'gallery/foto2.jpg', 'alt': 'Kegiatan PERSADA (Perkemahan Santri Diniyah)', 'category': 'kegiatan'},
        {'src': 'gallery/foto3.png', 'alt': 'Ziarah Jawa Tengah Bersama Santriwan dan Santriwati', 'category': 'kegiatan'},
        {'src': 'gallery/foto4.jpg', 'alt': 'Juara Kegiatan PORSADIN (Pekan Olahraga dan Seni Antar Diniyah) Tingkat Kecamatan', 'category': 'prestasi'},
        {'src': 'gallery/foto5.jpg', 'alt': 'Juara Kegiatan PORSADIN (Pekan Olahraga dan Seni Antar Diniyah) Tingkat Kecamatan', 'category': 'prestasi'},
        {'src': 'gallery/foto6.jpg', 'alt': 'Pawai Ta’aruf Santri', 'category': 'kegiatan'},
        {'src': 'gallery/foto9.jpg', 'alt': 'Haflah Akhirussanah Penampilan Santri', 'category': 'kegiatan'},
        {'src': 'gallery/foto7.jpg', 'alt': 'Pembagian Kenang-Kenangan Santri Kelas 4', 'category': 'pembelajaran'},
        {'src': 'gallery/foto8.png', 'alt': 'Pembagian Ta’jil Pada Bulan Ramadhan', 'category': 'kegiatan'},
        {'src': 'gallery/foto10.jpg', 'alt': 'Mengikuti Kegiatan Upacara Dalam Rangka Hari Santri Nasional', 'category': 'kegiatan'},
        {'src': 'gallery/foto14.jpg', 'alt': 'Maulid Nabi Muhammad SAW', 'category': 'kegiatan'},
        {'src': 'gallery/foto12.png', 'alt': 'Santri Kelas 4', 'category': 'pembelajaran'},
        {'src': 'gallery/foto13.jpg', 'alt': 'Penyerahan Ijazah Santri Kelas 4', 'category': 'pembelajaran'},
        {'src': 'gallery/foto16.jpg', 'alt': 'Piala PORSADIN', 'category': 'prestasi'},
        {'src': 'gallery/foto17.jpg', 'alt': 'Dewan Assatidz', 'category': 'pembelajaran'},
        {'src': 'gallery/foto18.jpg', 'alt': 'Kunjungan Tim Monitoring UABD (Dinas Pendidikan Kota Tegal, DPRD Kota Tegal, FKDT Kota Tegal)', 'category': 'kegiatan'},
    ],
    # Data khusus untuk halaman PSDB (sesuai brosur resmi 2026/2027)
    'psdb_info': {
        'title': 'Penerimaan Santri Didik Baru',
        'tahun_ajaran': '2026/2027',
        'subtitle': 'Bergabunglah bersama keluarga besar MDTA Nurul Huda Muarareja!',
        'description': 'Kami membuka kesempatan bagi calon santri untuk menempuh pendidikan diniyah berkualitas dengan kurikulum terpadu, bimbingan Dewan Asatidz berpengalaman, dan lingkungan Islami yang kondusif.',
        'image': 'psdb-banner.jpg',
        'contact_person': 'Ustadzah Afi',
        'whatsapp_number': '6282323939692',
        'whatsapp_message': 'Assalamualaikum, saya ingin mendaftar Penerimaan Santri Didik Baru di MDTA Nurul Huda Muarareja. Mohon informasinya.',
        'gelombang': [
            {'nama': 'Gelombang 1', 'waktu': 'Februari – Maret 2026'},
            {'nama': 'Gelombang 2', 'waktu': 'April – Mei 2026'},
        ],
        'persyaratan': [
            'Membawa Fotokopi Kartu Keluarga (KK)',
            'Membawa Fotokopi Akta Kelahiran',
            'Mengisi Formulir Pendaftaran',
            'Membayar Biaya Pendaftaran',
        ],
        'biaya': [
            {'item': 'Biaya Pendaftaran', 'nominal': 'Rp 40.000'},
            {'item': 'SPP 1 Bulan', 'nominal': 'Rp 25.000'},
            {'item': 'Buku Iqro', 'nominal': 'Rp 15.000'},
            {'item': 'Buku Prestasi', 'nominal': 'Rp 20.000'},
            {'item': 'Uang Gedung', 'nominal': 'Rp 200.000'},
        ],
        'total_biaya': 'Rp 300.000',
        'catatan_seragam': 'Seragam dapat dibeli terpisah pada Bapak Suhirto (0882-3233-8955).',
        'fasilitas': [
            'Gedung milik sendiri',
            'Ruang kelas permanen & nyaman',
            'Area parkir yang aman',
            'Fasilitas sanitasi bersih dan layak',
        ],
    },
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


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """Halaman Kontak"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()

        if not name or not email or not message:
            flash('Mohon lengkapi nama, email, dan pesan Anda terlebih dahulu.', 'error')
            return redirect(url_for('contact'))

        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        entry = (
            f"\n{'=' * 50}\n"
            f"Waktu: {timestamp}\n"
            f"Nama: {name}\n"
            f"Email: {email}\n"
            f"Pesan: {message}\n"
        )
        try:
            messages_path = os.path.join(os.path.dirname(__file__), 'messages.txt')
            with open(messages_path, 'a', encoding='utf-8') as f:
                f.write(entry)
        except OSError:
            # Tetap berhasil di lingkungan read-only seperti Vercel serverless
            pass

        flash(f'Terima kasih, {name}. Pesan Anda telah kami terima dan akan segera kami tindak lanjuti.', 'success')
        return redirect(url_for('contact'))

    return render_template('contact.html', data=madrasah_data)


if __name__ == '__main__':
    app.run(debug=True)