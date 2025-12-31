"""
Treatment Recommendations Module
Specific treatments for 4 disease types
Based on veterinary guidelines for poultry
"""

TREATMENTS = {
    "healthy": {
        "title": "Ayam Sehat ✅",
        "summary": "Ayam dalam kondisi sehat. Feses normal berwarna coklat dengan urate putih. Lanjutkan perawatan rutin untuk menjaga kesehatan.",
        "color": "#22c55e",
        "cost_estimate": {
            "min": 5000,
            "max": 15000,
            "currency": "Rp",
            "per": "ekor/bulan",
            "description": "Biaya pemeliharaan rutin (vitamin, vaksin)"
        },
        "recovery": {
            "duration": "-",
            "description": "Tidak memerlukan pemulihan"
        },
        "sections": [
            {
                "title": "🍽️ Pakan & Nutrisi Harian",
                "items": [
                    "Pakan layer/grower berkualitas 100-130g/hari",
                    "Protein 16-18% untuk ayam dewasa",
                    "Air minum bersih ad libitum, ganti 2x sehari",
                    "Grit/kerikil untuk pencernaan",
                    "Sayuran hijau (kangkung, bayam) 2-3x/minggu"
                ]
            },
            {
                "title": "💊 Vitamin & Suplemen Rutin",
                "items": [
                    "Vita Chicks/Vitastress - 1g/liter, 1x seminggu",
                    "Vitamin AD3E - 1ml/liter, 2x seminggu",
                    "Kalsium (tepung tulang/kulit kerang) untuk layer",
                    "Probiotik - 1x seminggu untuk kesehatan usus",
                    "Elektrolit saat cuaca panas"
                ]
            },
            {
                "title": "💉 Jadwal Vaksinasi",
                "items": [
                    "ND (Newcastle) - setiap 3-4 bulan",
                    "IBD/Gumboro - umur 14-21 hari",
                    "Fowl Pox - umur 6-8 minggu",
                    "AI (Flu Burung) - sesuai rekomendasi daerah",
                    "Catat semua jadwal vaksinasi!"
                ]
            },
            {
                "title": "🏠 Manajemen Kandang",
                "items": [
                    "Bersihkan feses harian atau 2 hari sekali",
                    "Ganti sekam penuh setiap 2-3 minggu",
                    "Ventilasi cukup, hindari lembab",
                    "Desinfeksi kandang 1x sebulan",
                    "Kepadatan maks 5-7 ekor/m² untuk broiler"
                ]
            }
        ]
    },
    
    "coccidiosis": {
        "title": "⚠️ Coccidiosis (Koksidiosis)",
        "summary": "Infeksi parasit Eimeria pada usus. Feses berdarah/berlendir. Tingkat kematian tinggi pada ayam muda. Perlu pengobatan segera 5-7 hari.",
        "color": "#ef4444",
        "cost_estimate": {
            "min": 25000,
            "max": 75000,
            "currency": "Rp",
            "per": "ekor/pengobatan",
            "description": "Termasuk obat anti-koksidia, vitamin K, dan elektrolit"
        },
        "recovery": {
            "duration": "7-14 hari",
            "description": "Pengobatan 5-7 hari, pemulihan penuh 1-2 minggu setelahnya"
        },
        "sections": [
            {
                "title": "💊 Obat Anti-Koksidia (WAJIB)",
                "items": [
                    "Amprolium (Corid/Amprol) - 1.5-2ml/liter air, 5-7 hari",
                    "Toltrazuril (Baycox 2.5%) - 1ml/liter air, 2 hari berturut",
                    "Sulfa-Quinoxaline - 1g/liter air, 3-5 hari",
                    "Diclazuril (Diclosol) - sesuai label",
                    "⚠️ JANGAN hentikan pengobatan sebelum waktu selesai!"
                ]
            },
            {
                "title": "🩸 Atasi Perdarahan & Anemia",
                "items": [
                    "Vitamin K3 (Menadione) - 2-4mg/kg pakan, sangat penting!",
                    "Vitamin B12 - untuk produksi sel darah",
                    "Ferro (zat besi) - 50-100mg/kg pakan",
                    "Jika feses sangat berdarah, konsultasi dokter hewan"
                ]
            },
            {
                "title": "🍽️ Nutrisi Pemulihan",
                "items": [
                    "Pakan wet mash (bubur) jika lemas",
                    "Vitamin A - 10.000 IU/kg pakan untuk mukosa usus",
                    "Vitamin E + Selenium - antioksidan",
                    "Probiotik - SETELAH pengobatan selesai",
                    "Elektrolit + gula (2-5%) untuk energi"
                ]
            },
            {
                "title": "🧹 Sanitasi Kandang (KRITIS)",
                "items": [
                    "GANTI TOTAL sekam/litter yang basah",
                    "Kandang harus KERING - Eimeria butuh kelembaban",
                    "Desinfektan: Kresol 3%, TH4+, atau Virkon S",
                    "Ookista tahan desinfektan biasa - gunakan api/panas",
                    "Isolasi ayam sakit dari yang sehat"
                ]
            },
            {
                "title": "🛡️ Pencegahan Kambuh",
                "items": [
                    "Anticoccidial dalam pakan (Monensin, Salinomycin)",
                    "Rotasi obat setiap 2-3 bulan cegah resistensi",
                    "Vaksin Coccivac tersedia (untuk DOC)",
                    "Jaga litasi kering (kelembaban <25%)",
                    "Hindari overcrowding"
                ]
            }
        ]
    },
    
    "salmonella": {
        "title": "⚠️ Salmonella (Salmonellosis/Pullorum)",
        "summary": "Infeksi bakteri Salmonella. Feses encer keputihan/kekuningan, ayam lesu. Bersifat ZOONOSIS (menular ke manusia). Perlu antibiotik dan isolasi ketat.",
        "color": "#eab308",
        "cost_estimate": {
            "min": 30000,
            "max": 100000,
            "currency": "Rp",
            "per": "ekor/pengobatan",
            "description": "Termasuk antibiotik, elektrolit, probiotik, dan vitamin"
        },
        "recovery": {
            "duration": "10-21 hari",
            "description": "Antibiotik 5-7 hari, pemulihan 1-2 minggu. Ayam bisa tetap carrier."
        },
        "sections": [
            {
                "title": "💊 Antibiotik (WAJIB - 5-7 hari)",
                "items": [
                    "Enrofloxacin (Baytril) - 10mg/kg BB atau 0.5ml/liter air",
                    "Amoxicillin - 10-20mg/kg BB, 2x sehari",
                    "Oxytetracycline (OTC) - 1-2g/liter air minum",
                    "Neomycin - 10mg/kg BB, efektif untuk usus",
                    "⚠️ Hindari pemberian telur/daging 7-14 hari setelah AB"
                ]
            },
            {
                "title": "🚧 Isolasi & Biosekuriti",
                "items": [
                    "PISAHKAN ayam sakit SEGERA dari flock",
                    "Gunakan peralatan makan/minum terpisah",
                    "Pakai sarung tangan & alas kaki khusus",
                    "Cuci tangan dengan sabun sebelum & sesudah",
                    "Desinfeksi area secara rutin"
                ]
            },
            {
                "title": "💧 Rehidrasi & Elektrolit",
                "items": [
                    "Elektrolit unggas - 2-5g/liter air",
                    "Oralit: Gula 20g + Garam 3.5g/liter air",
                    "Berikan air sedikit-sedikit tapi sering",
                    "Jaga suhu kandang hangat (30-32°C untuk DOC)",
                    "Monitor: ayam harus minum minimal"
                ]
            },
            {
                "title": "🍽️ Pakan & Suplemen",
                "items": [
                    "Pakan mudah cerna, hindari yang berjamur",
                    "Vitamin B-complex untuk nafsu makan",
                    "Vitamin C - 100-200mg/liter untuk imun",
                    "Probiotik (Lactobacillus) SETELAH antibiotik",
                    "Herbal: kunyit, bawang putih (imunostimulan)"
                ]
            },
            {
                "title": "🚨 PERINGATAN ZOONOSIS",
                "items": [
                    "❌ JANGAN konsumsi telur dari ayam terinfeksi",
                    "❌ JANGAN makan daging tanpa dimasak matang",
                    "Salmonella menyebabkan tifus/diare pada manusia",
                    "Cuci tangan 20 detik dengan sabun",
                    "Segera ke dokter jika ada gejala pada manusia"
                ]
            }
        ]
    },
    
    "newcastle": {
        "title": "🚨 Newcastle Disease (ND/Tetelo) - DARURAT!",
        "summary": "Penyakit virus SANGAT MENULAR dan MEMATIKAN. Feses hijau/putih encer, gangguan saraf. Mortalitas 90-100%. SEGERA isolasi total dan hubungi dokter hewan!",
        "color": "#f97316",
        "cost_estimate": {
            "min": 50000,
            "max": 200000,
            "currency": "Rp",
            "per": "ekor/perawatan",
            "description": "Perawatan suportif saja. Banyak ayam tidak terselamatkan. Pertimbangkan culling."
        },
        "recovery": {
            "duration": "Sulit diprediksi",
            "description": "Mortalitas 90-100%. Ayam sembuh tetap carrier seumur hidup. Proses 2-4 minggu jika bertahan."
        },
        "sections": [
            {
                "title": "🚨 LANGKAH DARURAT PERTAMA",
                "items": [
                    "⛔ ISOLASI TOTAL ayam sakit SEGERA!",
                    "📞 HUBUNGI dokter hewan/Dinas Peternakan",
                    "🚫 JANGAN bawa ayam ke pasar/tempat lain",
                    "ND adalah penyakit HEWAN MENULAR STRATEGIS",
                    "Mortalitas bisa 100% dalam 3-5 hari!"
                ]
            },
            {
                "title": "💊 Perawatan Suportif (Tidak Ada Obat Spesifik)",
                "items": [
                    "‼️ TIDAK ADA antivirus untuk Newcastle!",
                    "Antibiotik cegah infeksi sekunder (Enrofloxacin)",
                    "Vitamin A - 20.000 IU/kg pakan (mukosa)",
                    "Vitamin E+Se - antioksidan dosis tinggi",
                    "Vitamin C - 200-500mg/liter (imun booster)"
                ]
            },
            {
                "title": "🌡️ Manajemen Gejala",
                "items": [
                    "Elektrolit+glukosa untuk energy",
                    "Suapi cairan jika tidak mau minum",
                    "Jaga suhu kandang stabil (±28-30°C)",
                    "Pisahkan yg menunjukkan gejala saraf",
                    "Gejala saraf (tortikolis): prognosis buruk"
                ]
            },
            {
                "title": "🧹 Biosekuriti MAKSIMAL",
                "items": [
                    "Desinfeksi: Formalin 2%, NaOH 2%, Virkon S",
                    "BAKAR atau KUBUR DALAM ayam mati",
                    "Jangan gunakan peralatan untuk flock lain",
                    "Karantina kandang minimal 2-3 minggu",
                    "Musnahkan telur dari ayam terinfeksi"
                ]
            },
            {
                "title": "💉 PENCEGAHAN = VAKSINASI",
                "items": [
                    "Vaksin ND WAJIB setiap 3-4 bulan!",
                    "DOC: ND La Sota/Clone 45 (tetes mata)",
                    "Booster: ND Killed/IB ND (suntik)",
                    "Vaksin SEBELUM wabah, bukan saat wabah",
                    "⚠️ Ayam sembuh tetap CARRIER seumur hidup"
                ]
            },
            {
                "title": "📋 Gejala yang Harus Diwaspadai",
                "items": [
                    "Feses hijau encer + putih (urate berlebih)",
                    "Batuk, bersin, ngorok (sistem respirasi)",
                    "Tortikolis (leher terpelintir) - gejala saraf",
                    "Paralisis kaki/sayap",
                    "Penurunan produksi telur drastis"
                ]
            }
        ]
    }
}


def get_treatment(disease_key):
    """
    Get treatment recommendations for disease
    
    Args:
        disease_key: Disease identifier (coccidiosis, healthy, newcastle, salmonella)
        
    Returns:
        dict: Treatment recommendations
    """
    return TREATMENTS.get(disease_key, TREATMENTS["healthy"])


def get_severity_level(disease_key):
    """Get severity level (0-4) for disease"""
    severity = {
        "healthy": 0,
        "salmonella": 2,
        "coccidiosis": 3,
        "newcastle": 4
    }
    return severity.get(disease_key, 1)


def get_urgency_message(disease_key):
    """Get urgency message for disease"""
    messages = {
        "healthy": "Tidak ada tindakan darurat diperlukan.",
        "salmonella": "Perlu pengobatan dalam 24-48 jam.",
        "coccidiosis": "Perlu pengobatan SEGERA dalam 12-24 jam.",
        "newcastle": "DARURAT! Isolasi dan hubungi dokter hewan SEKARANG!"
    }
    return messages.get(disease_key, "Konsultasikan dengan dokter hewan.")