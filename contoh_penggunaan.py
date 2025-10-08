"""
CONTOH PENGGUNAAN SENTIMENT ANALYZER
Demonstrasi berbagai cara menggunakan sistem analisis sentimen
"""

from sentiment_analysis_local import SentimentAnalyzer

print("="*80)
print(" CONTOH PENGGUNAAN SENTIMENT ANALYZER ".center(80, "="))
print("="*80 + "\n")

# Inisialisasi analyzer
print("1. Inisialisasi Analyzer...")
analyzer = SentimentAnalyzer(verbose=False)
print("   ✓ Analyzer siap digunakan\n")

# ============================================================================
# CONTOH 1: Analisis Review Tunggal
# ============================================================================
print("="*80)
print(" CONTOH 1: Analisis Review Tunggal ".center(80))
print("="*80)

review1 = "Produk sangat bagus dan berkualitas! Saya sangat puas dengan pembelian ini."
print(f"\nReview: {review1}")
print("\nProses analisis...")

result1 = analyzer.analyze_sentiment(review1)

print(f"\nHasil:")
print(f"  Sentimen: {result1['sentiment_label'].upper()}")
print(f"  Skor Polaritas: {result1['polarity_score']}")
print(f"  Kata Positif: {', '.join(result1['positive_words'])}")
print(f"  Kata Negatif: {', '.join(result1['negative_words']) if result1['negative_words'] else '-'}")
print(f"  Tingkat Pengenalan: {result1['recognition_rate']}%")


# ============================================================================
# CONTOH 2: Analisis Batch (Multiple Reviews)
# ============================================================================
print("\n" + "="*80)
print(" CONTOH 2: Analisis Batch (Multiple Reviews) ".center(80))
print("="*80)

reviews_batch = [
    "Harga terlalu mahal dan kualitasnya mengecewakan",
    "Pengiriman cepat dan produk sesuai deskripsi",
    "Biasa saja, tidak ada yang istimewa",
    "Sangat recommended! Kualitas bagus dan harga terjangkau",
    "Produk rusak saat sampai, sangat kecewa"
]

print(f"\nMenganalisis {len(reviews_batch)} reviews...\n")

results_batch = analyzer.analyze_batch(reviews_batch)

print("Hasil Analisis:")
print("-" * 80)
for idx, (review, result) in enumerate(zip(reviews_batch, results_batch), 1):
    sentiment_icon = {
        'positif': '😊',
        'negatif': '😞',
        'netral': '😐'
    }
    icon = sentiment_icon.get(result['sentiment_label'], '❓')

    print(f"{idx}. {icon} {result['sentiment_label'].upper():8s} (skor: {result['polarity_score']:+.4f})")
    print(f"   Review: {review[:60]}...")
    print()


# ============================================================================
# CONTOH 3: Statistik dari Multiple Reviews
# ============================================================================
print("="*80)
print(" CONTOH 3: Statistik dari Multiple Reviews ".center(80))
print("="*80 + "\n")

stats = analyzer.get_statistics(results_batch)

print(f"Total Reviews: {stats['total_reviews']}")
print(f"\nDistribusi Sentimen:")
print(f"  • Positif: {stats['positif']} review ({stats['positif_pct']}%)")
print(f"  • Netral:  {stats['netral']} review ({stats['netral_pct']}%)")
print(f"  • Negatif: {stats['negatif']} review ({stats['negatif_pct']}%)")
print(f"\nSkor Polaritas:")
print(f"  • Rata-rata: {stats['avg_polarity']:+.4f}")
print(f"  • Maksimum:  {stats['max_polarity']:+.4f}")
print(f"  • Minimum:   {stats['min_polarity']:+.4f}")

if stats['top_positive_words']:
    print(f"\nTop Kata Positif:")
    for kata, count in stats['top_positive_words']:
        print(f"  • {kata}: {count}x")

if stats['top_negative_words']:
    print(f"\nTop Kata Negatif:")
    for kata, count in stats['top_negative_words']:
        print(f"  • {kata}: {count}x")


# ============================================================================
# CONTOH 4: Manajemen Lexicon
# ============================================================================
print("\n" + "="*80)
print(" CONTOH 4: Manajemen Lexicon ".center(80))
print("="*80 + "\n")

print("Jumlah kata dalam lexicon awal:", len(analyzer.lexicon_map))

# Tambah kata baru
print("\n→ Menambah kata baru 'luar biasa' dengan skor 0.95")
analyzer.add_word_to_lexicon('luar biasa', 0.95)

# Update kata yang ada
print("\n→ Mengupdate skor kata 'bagus' menjadi 0.85")
analyzer.update_word_in_lexicon('bagus', 0.85)

print("\nJumlah kata dalam lexicon sekarang:", len(analyzer.lexicon_map))

# Test dengan kata baru
test_review = "Produk ini luar biasa bagus!"
print(f"\nTest dengan kata baru: '{test_review}'")
test_result = analyzer.analyze_sentiment(test_review)
print(f"Sentimen: {test_result['sentiment_label'].upper()}")
print(f"Skor: {test_result['polarity_score']}")
print(f"Kata positif yang ditemukan: {', '.join(test_result['positive_words'])}")


# ============================================================================
# CONTOH 5: Export Hasil ke File
# ============================================================================
print("\n" + "="*80)
print(" CONTOH 5: Export Hasil ke File ".center(80))
print("="*80 + "\n")

# Export ke JSON
json_file = "contoh_export.json"
print(f"→ Export ke JSON: {json_file}")
analyzer.export_to_json(results_batch, json_file)

# Export ke CSV
csv_file = "contoh_export.csv"
print(f"→ Export ke CSV: {csv_file}")
analyzer.export_to_csv(results_batch, csv_file)

# Export ke TXT
txt_file = "contoh_export.txt"
print(f"→ Export ke TXT: {txt_file}")
analyzer.export_to_txt(results_batch, txt_file)


# ============================================================================
# CONTOH 6: Analisis Perbandingan
# ============================================================================
print("\n" + "="*80)
print(" CONTOH 6: Analisis Perbandingan Produk ".center(80))
print("="*80 + "\n")

produk_a = [
    "Produk A sangat bagus dan berkualitas",
    "Harga produk A terjangkau",
    "Saya sangat suka produk A"
]

produk_b = [
    "Produk B mengecewakan",
    "Kualitas produk B buruk",
    "Produk B terlalu mahal"
]

results_a = analyzer.analyze_batch(produk_a)
results_b = analyzer.analyze_batch(produk_b)

stats_a = analyzer.get_statistics(results_a)
stats_b = analyzer.get_statistics(results_b)

print("Perbandingan:")
print("-" * 80)
print(f"{'Metrik':<30} {'Produk A':<20} {'Produk B':<20}")
print("-" * 80)
print(f"{'Total Review':<30} {stats_a['total_reviews']:<20} {stats_b['total_reviews']:<20}")
print(f"{'Sentimen Positif':<30} {stats_a['positif_pct']}%{'':<17} {stats_b['positif_pct']}%")
print(f"{'Sentimen Negatif':<30} {stats_a['negatif_pct']}%{'':<17} {stats_b['negatif_pct']}%")
print(f"{'Avg Polarity Score':<30} {stats_a['avg_polarity']:+.4f}{'':<15} {stats_b['avg_polarity']:+.4f}")
print("-" * 80)

if stats_a['avg_polarity'] > stats_b['avg_polarity']:
    print(f"\n✓ Produk A lebih positif daripada Produk B")
    print(f"  Selisih skor: {stats_a['avg_polarity'] - stats_b['avg_polarity']:+.4f}")
else:
    print(f"\n✓ Produk B lebih positif daripada Produk A")
    print(f"  Selisih skor: {stats_b['avg_polarity'] - stats_a['avg_polarity']:+.4f}")


# ============================================================================
# CONTOH 7: Filter Reviews Berdasarkan Sentimen
# ============================================================================
print("\n" + "="*80)
print(" CONTOH 7: Filter Reviews Berdasarkan Sentimen ".center(80))
print("="*80 + "\n")

all_reviews = [
    "Sangat puas dengan pembelian ini",
    "Produk mengecewakan",
    "Biasa saja",
    "Kualitas bagus dan harga terjangkau",
    "Tidak recommended, banyak kekurangan"
]

print("Menganalisis semua reviews...")
all_results = analyzer.analyze_batch(all_reviews)

# Filter reviews positif
positive_reviews = [r for r in all_results if r['sentiment_label'] == 'positif']
negative_reviews = [r for r in all_results if r['sentiment_label'] == 'negatif']
neutral_reviews = [r for r in all_results if r['sentiment_label'] == 'netral']

print(f"\nReviews Positif ({len(positive_reviews)}):")
for r in positive_reviews:
    print(f"  • {r['review_text']} (skor: {r['polarity_score']:+.4f})")

print(f"\nReviews Negatif ({len(negative_reviews)}):")
for r in negative_reviews:
    print(f"  • {r['review_text']} (skor: {r['polarity_score']:+.4f})")

print(f"\nReviews Netral ({len(neutral_reviews)}):")
for r in neutral_reviews:
    print(f"  • {r['review_text']} (skor: {r['polarity_score']:+.4f})")


# ============================================================================
# CONTOH 8: Mencari Review Paling Positif dan Negatif
# ============================================================================
print("\n" + "="*80)
print(" CONTOH 8: Review Paling Ekstrem ".center(80))
print("="*80 + "\n")

# Urutkan berdasarkan skor
sorted_results = sorted(all_results, key=lambda x: x['polarity_score'], reverse=True)

print("Review Paling Positif:")
most_positive = sorted_results[0]
print(f"  Review: {most_positive['review_text']}")
print(f"  Skor: {most_positive['polarity_score']:+.4f}")
print(f"  Kata positif: {', '.join(most_positive['positive_words'])}")

print("\nReview Paling Negatif:")
most_negative = sorted_results[-1]
print(f"  Review: {most_negative['review_text']}")
print(f"  Skor: {most_negative['polarity_score']:+.4f}")
print(f"  Kata negatif: {', '.join(most_negative['negative_words'])}")


# ============================================================================
# RINGKASAN
# ============================================================================
print("\n" + "="*80)
print(" RINGKASAN ".center(80))
print("="*80 + "\n")

print("Contoh penggunaan yang telah didemonstrasikan:")
print("  1. ✓ Analisis review tunggal")
print("  2. ✓ Analisis batch (multiple reviews)")
print("  3. ✓ Menghitung statistik")
print("  4. ✓ Manajemen lexicon (tambah/update kata)")
print("  5. ✓ Export hasil ke berbagai format")
print("  6. ✓ Analisis perbandingan produk")
print("  7. ✓ Filter reviews berdasarkan sentimen")
print("  8. ✓ Mencari review paling ekstrem")

print("\nFile yang dihasilkan:")
print(f"  • {json_file}")
print(f"  • {csv_file}")
print(f"  • {txt_file}")
print(f"  • lexicon_data.json (updated)")
print(f"  • reviews_data.json")

print("\n" + "="*80)
print(" SELESAI ".center(80))
print("="*80 + "\n")

print("Untuk penggunaan interaktif, jalankan:")
print("  python3 sentiment_analysis_local.py")
