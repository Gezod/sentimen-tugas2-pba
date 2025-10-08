"""
ANALISIS SENTIMEN LEXICON-BASED LENGKAP - VERSI LOKAL
Sistem Analisis Sentimen Berbahasa Indonesia (Tanpa Database)

Fitur:
- Analisis sentimen lexicon-based
- Penyimpanan data lokal (JSON)
- Mode interaktif dan batch processing
- Export hasil ke file (JSON, CSV, TXT)
- Statistik lengkap
- Manajemen lexicon (tambah, edit, hapus kata)

Author: Sentiment Analysis System
Version: 2.0.0 (Local Version)
"""

import json
import csv
import os
from datetime import datetime
from typing import Dict, List, Tuple, Optional
import re
from collections import Counter


class Colors:
    """ANSI color codes untuk terminal output"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


class SentimentAnalyzer:
    """
    Class utama untuk analisis sentimen lexicon-based
    """

    def __init__(self, lexicon_file: str = 'lexicon_data.json',
                 reviews_file: str = 'reviews_data.json',
                 verbose: bool = True):
        """
        Inisialisasi analyzer dengan file lokal

        Args:
            lexicon_file: Path ke file lexicon JSON
            reviews_file: Path ke file reviews JSON
            verbose: Tampilkan log detail (default: True)
        """
        self.verbose = verbose
        self.lexicon_file = lexicon_file
        self.reviews_file = reviews_file
        self.lexicon_map: Dict[str, float] = {}
        self.reviews_data: List[Dict] = []

        self._load_lexicon()
        self._load_reviews()

    def _print(self, message: str, color: str = ""):
        """Print dengan warna jika verbose enabled"""
        if self.verbose:
            print(f"{color}{message}{Colors.END if color else ''}")

    def _load_lexicon(self):
        """Load lexicon dari file JSON lokal"""
        try:
            if os.path.exists(self.lexicon_file):
                with open(self.lexicon_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.lexicon_map = {item['kata'].lower(): float(item['skor_polaritas'])
                                       for item in data}
                self._print(f"✓ Loaded {len(self.lexicon_map)} kata dari {self.lexicon_file}", Colors.GREEN)
            else:
                self._create_default_lexicon()
        except Exception as e:
            self._print(f"✗ Error loading lexicon: {e}", Colors.RED)
            self._create_default_lexicon()

    def _create_default_lexicon(self):
        """Buat lexicon default jika file tidak ada"""
        default_lexicon = [
            # Kata Positif
            {"kata": "bagus", "skor_polaritas": 0.8},
            {"kata": "baik", "skor_polaritas": 0.7},
            {"kata": "suka", "skor_polaritas": 0.9},
            {"kata": "senang", "skor_polaritas": 0.8},
            {"kata": "indah", "skor_polaritas": 0.7},
            {"kata": "cantik", "skor_polaritas": 0.7},
            {"kata": "nyaman", "skor_polaritas": 0.8},
            {"kata": "terjangkau", "skor_polaritas": 0.6},
            {"kata": "murah", "skor_polaritas": 0.6},
            {"kata": "cepat", "skor_polaritas": 0.5},
            {"kata": "berkualitas", "skor_polaritas": 0.9},
            {"kata": "mantap", "skor_polaritas": 0.8},
            {"kata": "recommended", "skor_polaritas": 0.9},
            {"kata": "puas", "skor_polaritas": 0.9},
            {"kata": "sempurna", "skor_polaritas": 1.0},
            {"kata": "hebat", "skor_polaritas": 0.8},
            {"kata": "keren", "skor_polaritas": 0.7},
            {"kata": "menarik", "skor_polaritas": 0.6},
            {"kata": "ringan", "skor_polaritas": 0.5},
            {"kata": "awet", "skor_polaritas": 0.7},

            # Kata Negatif
            {"kata": "buruk", "skor_polaritas": -0.8},
            {"kata": "jelek", "skor_polaritas": -0.7},
            {"kata": "tidak", "skor_polaritas": -0.3},
            {"kata": "benci", "skor_polaritas": -0.9},
            {"kata": "kecewa", "skor_polaritas": -0.8},
            {"kata": "mahal", "skor_polaritas": -0.6},
            {"kata": "lama", "skor_polaritas": -0.4},
            {"kata": "lambat", "skor_polaritas": -0.5},
            {"kata": "kecil", "skor_polaritas": -0.3},
            {"kata": "rusak", "skor_polaritas": -0.9},
            {"kata": "cacat", "skor_polaritas": -0.9},
            {"kata": "kotor", "skor_polaritas": -0.7},
            {"kata": "jelek", "skor_polaritas": -0.7},
            {"kata": "payah", "skor_polaritas": -0.8},
            {"kata": "mengecewakan", "skor_polaritas": -0.9},
            {"kata": "terburuk", "skor_polaritas": -1.0},
            {"kata": "menyesal", "skor_polaritas": -0.8},
            {"kata": "gagal", "skor_polaritas": -0.7},
            {"kata": "berat", "skor_polaritas": -0.4},
            {"kata": "mudah", "skor_polaritas": -0.3},

            # Kata Netral/Context
            {"kata": "tersedia", "skor_polaritas": 0.0},
            {"kata": "berbagai", "skor_polaritas": 0.0},
            {"kata": "warna", "skor_polaritas": 0.0},
            {"kata": "ukuran", "skor_polaritas": 0.0},
            {"kata": "sesuai", "skor_polaritas": 0.1},
            {"kata": "pilihan", "skor_polaritas": 0.0},
            {"kata": "namun", "skor_polaritas": 0.0},
            {"kata": "agak", "skor_polaritas": -0.1},
            {"kata": "produk", "skor_polaritas": 0.0},
            {"kata": "barang", "skor_polaritas": 0.0},
        ]

        with open(self.lexicon_file, 'w', encoding='utf-8') as f:
            json.dump(default_lexicon, f, ensure_ascii=False, indent=2)

        self.lexicon_map = {item['kata'].lower(): float(item['skor_polaritas'])
                           for item in default_lexicon}

        self._print(f"✓ Created default lexicon dengan {len(self.lexicon_map)} kata", Colors.GREEN)

    def _load_reviews(self):
        """Load reviews dari file JSON lokal"""
        try:
            if os.path.exists(self.reviews_file):
                with open(self.reviews_file, 'r', encoding='utf-8') as f:
                    self.reviews_data = json.load(f)
                self._print(f"✓ Loaded {len(self.reviews_data)} reviews dari {self.reviews_file}", Colors.GREEN)
            else:
                self.reviews_data = []
                self._save_reviews()
                self._print(f"✓ Created new reviews file: {self.reviews_file}", Colors.GREEN)
        except Exception as e:
            self._print(f"✗ Error loading reviews: {e}", Colors.RED)
            self.reviews_data = []

    def _save_lexicon(self):
        """Simpan lexicon ke file JSON"""
        try:
            lexicon_list = [{"kata": kata, "skor_polaritas": skor}
                          for kata, skor in self.lexicon_map.items()]
            with open(self.lexicon_file, 'w', encoding='utf-8') as f:
                json.dump(lexicon_list, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            self._print(f"✗ Error saving lexicon: {e}", Colors.RED)
            return False

    def _save_reviews(self):
        """Simpan reviews ke file JSON"""
        try:
            with open(self.reviews_file, 'w', encoding='utf-8') as f:
                json.dump(self.reviews_data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            self._print(f"✗ Error saving reviews: {e}", Colors.RED)
            return False

    def reload_lexicon(self):
        """Reload lexicon dari file"""
        self.lexicon_map = {}
        self._load_lexicon()

    def tokenize(self, text: str) -> List[str]:
        """
        Tokenisasi text menjadi kata-kata

        Args:
            text: Text review yang akan di-tokenisasi

        Returns:
            List kata-kata yang sudah dibersihkan
        """
        text = text.lower()
        text = re.sub(r'[^a-z0-9\s]', ' ', text)
        words = text.split()
        words = [w for w in words if len(w) > 0]
        return words

    def analyze_sentiment(self, review_text: str) -> Dict:
        """
        Analisis sentimen dari review text

        Args:
            review_text: Text review yang akan dianalisis

        Returns:
            Dictionary berisi hasil analisis lengkap
        """
        words = self.tokenize(review_text)

        word_analysis = []
        total_score = 0
        words_found = 0
        positive_words = []
        negative_words = []
        neutral_words = []

        for word in words:
            score = self.lexicon_map.get(word, 0)
            is_found = word in self.lexicon_map

            word_info = {
                'kata': word,
                'skor': score,
                'ditemukan': is_found
            }
            word_analysis.append(word_info)

            if is_found:
                words_found += 1
                total_score += score

                if score > 0:
                    positive_words.append(word)
                elif score < 0:
                    negative_words.append(word)
                else:
                    neutral_words.append(word)

        polarity_score = total_score / len(words) if len(words) > 0 else 0

        if polarity_score > 0.05:
            sentiment_label = 'positif'
        elif polarity_score < -0.05:
            sentiment_label = 'negatif'
        else:
            sentiment_label = 'netral'

        result = {
            'review_text': review_text,
            'polarity_score': round(polarity_score, 4),
            'sentiment_label': sentiment_label,
            'word_analysis': word_analysis,
            'total_words': len(words),
            'words_found': words_found,
            'words_not_found': len(words) - words_found,
            'total_score': round(total_score, 4),
            'positive_words': positive_words,
            'negative_words': negative_words,
            'neutral_words': neutral_words,
            'positive_count': len(positive_words),
            'negative_count': len(negative_words),
            'neutral_count': len(neutral_words),
            'recognition_rate': round((words_found / len(words) * 100), 2) if len(words) > 0 else 0,
            'calculation_details': f"Total kata: {len(words)} | Kata ditemukan: {words_found} | Total skor: {total_score:.4f} | Polaritas: {total_score:.4f} / {len(words)} = {polarity_score:.4f}",
            'timestamp': datetime.now().isoformat()
        }

        return result

    def analyze_batch(self, reviews: List[str]) -> List[Dict]:
        """
        Analisis batch untuk multiple reviews

        Args:
            reviews: List review text

        Returns:
            List hasil analisis
        """
        results = []
        for idx, review in enumerate(reviews, 1):
            self._print(f"\nAnalisis review {idx}/{len(reviews)}...", Colors.CYAN)
            result = self.analyze_sentiment(review)
            results.append(result)
        return results

    def save_analysis(self, result: Dict, save_to_file: bool = True) -> bool:
        """
        Simpan hasil analisis ke file lokal

        Args:
            result: Dictionary hasil analisis dari analyze_sentiment()
            save_to_file: Simpan ke file JSON (default: True)

        Returns:
            True jika berhasil, False jika gagal
        """
        if not save_to_file:
            return True

        try:
            self.reviews_data.append(result)
            self._save_reviews()
            self._print(f"✓ Analisis disimpan ke {self.reviews_file}", Colors.GREEN)
            return True
        except Exception as e:
            self._print(f"✗ Error saving analysis: {e}", Colors.RED)
            return False

    def get_statistics(self, results: List[Dict]) -> Dict:
        """
        Hitung statistik dari multiple hasil analisis

        Args:
            results: List hasil analisis

        Returns:
            Dictionary statistik
        """
        if not results:
            return {}

        sentiments = [r['sentiment_label'] for r in results]
        polarities = [r['polarity_score'] for r in results]

        stats = {
            'total_reviews': len(results),
            'positif': sentiments.count('positif'),
            'negatif': sentiments.count('negatif'),
            'netral': sentiments.count('netral'),
            'avg_polarity': round(sum(polarities) / len(polarities), 4),
            'max_polarity': round(max(polarities), 4),
            'min_polarity': round(min(polarities), 4),
            'positif_pct': round(sentiments.count('positif') / len(results) * 100, 2),
            'negatif_pct': round(sentiments.count('negatif') / len(results) * 100, 2),
            'netral_pct': round(sentiments.count('netral') / len(results) * 100, 2),
        }

        all_positive_words = []
        all_negative_words = []
        for r in results:
            all_positive_words.extend(r['positive_words'])
            all_negative_words.extend(r['negative_words'])

        stats['top_positive_words'] = Counter(all_positive_words).most_common(5)
        stats['top_negative_words'] = Counter(all_negative_words).most_common(5)

        return stats

    def print_analysis(self, result: Dict):
        """
        Print hasil analisis dalam format yang mudah dibaca

        Args:
            result: Dictionary hasil analisis dari analyze_sentiment()
        """
        print("\n" + Colors.BOLD + "="*80)
        print("HASIL ANALISIS SENTIMEN")
        print("="*80 + Colors.END)
        print(f"\n{Colors.CYAN}Review:{Colors.END} {result['review_text']}")
        print(f"\n{Colors.BOLD}{'─'*80}{Colors.END}")

        sentiment_color = {
            'positif': Colors.GREEN,
            'negatif': Colors.RED,
            'netral': Colors.YELLOW
        }
        color = sentiment_color.get(result['sentiment_label'], '')

        print(f"{color}Sentimen: {result['sentiment_label'].upper()}{Colors.END}")
        print(f"Skor Polaritas: {Colors.BOLD}{result['polarity_score']}{Colors.END}")
        print(f"{Colors.BOLD}{'─'*80}{Colors.END}")

        print(f"\n{Colors.CYAN}Detail Perhitungan:{Colors.END}")
        print(result['calculation_details'])
        print(f"Tingkat Pengenalan: {result['recognition_rate']}%")

        print(f"\n{Colors.CYAN}Distribusi Kata:{Colors.END}")
        print(f"  {Colors.GREEN}Positif:{Colors.END} {result['positive_count']} kata")
        print(f"  {Colors.RED}Negatif:{Colors.END} {result['negative_count']} kata")
        print(f"  {Colors.YELLOW}Netral:{Colors.END} {result['neutral_count']} kata")

        if result['positive_words']:
            print(f"  → Kata positif: {', '.join(result['positive_words'])}")
        if result['negative_words']:
            print(f"  → Kata negatif: {', '.join(result['negative_words'])}")

        print(f"\n{Colors.BOLD}{'─'*80}")
        print(f"Analisis Per Kata:")
        print(f"{'─'*80}{Colors.END}")
        print(f"{'No':<4} {'Kata':<20} {'Skor':<12} {'Status':<15}")
        print(f"{Colors.BOLD}{'─'*80}{Colors.END}")

        for idx, word in enumerate(result['word_analysis'], 1):
            if word['skor'] > 0:
                skor_color = Colors.GREEN
            elif word['skor'] < 0:
                skor_color = Colors.RED
            else:
                skor_color = Colors.YELLOW

            skor_str = f"{word['skor']:+.2f}" if word['skor'] != 0 else "0.00"
            status = f"{Colors.GREEN}✓ Ditemukan{Colors.END}" if word['ditemukan'] else f"{Colors.RED}✗ Tidak ada{Colors.END}"
            print(f"{idx:<4} {word['kata']:<20} {skor_color}{skor_str:<12}{Colors.END} {status}")

        print(Colors.BOLD + "="*80 + Colors.END + "\n")

    def print_statistics(self, stats: Dict):
        """Print statistik dalam format yang mudah dibaca"""
        print("\n" + Colors.BOLD + "="*80)
        print("STATISTIK ANALISIS")
        print("="*80 + Colors.END)

        print(f"\n{Colors.CYAN}Total Reviews:{Colors.END} {stats['total_reviews']}")
        print(f"\n{Colors.BOLD}Distribusi Sentimen:{Colors.END}")
        print(f"  {Colors.GREEN}Positif:{Colors.END} {stats['positif']} ({stats['positif_pct']}%)")
        print(f"  {Colors.YELLOW}Netral:{Colors.END}  {stats['netral']} ({stats['netral_pct']}%)")
        print(f"  {Colors.RED}Negatif:{Colors.END} {stats['negatif']} ({stats['negatif_pct']}%)")

        print(f"\n{Colors.BOLD}Skor Polaritas:{Colors.END}")
        print(f"  Rata-rata: {stats['avg_polarity']}")
        print(f"  Maksimum:  {stats['max_polarity']}")
        print(f"  Minimum:   {stats['min_polarity']}")

        if stats.get('top_positive_words'):
            print(f"\n{Colors.GREEN}Top 5 Kata Positif:{Colors.END}")
            for word, count in stats['top_positive_words']:
                print(f"  - {word}: {count}x")

        if stats.get('top_negative_words'):
            print(f"\n{Colors.RED}Top 5 Kata Negatif:{Colors.END}")
            for word, count in stats['top_negative_words']:
                print(f"  - {word}: {count}x")

        print(Colors.BOLD + "="*80 + Colors.END + "\n")

    def export_to_json(self, results: List[Dict], filename: str):
        """Export hasil analisis ke file JSON"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(results, f, ensure_ascii=False, indent=2)
            self._print(f"✓ Hasil diekspor ke {filename}", Colors.GREEN)
            return True
        except Exception as e:
            self._print(f"✗ Error export JSON: {e}", Colors.RED)
            return False

    def export_to_csv(self, results: List[Dict], filename: str):
        """Export hasil analisis ke file CSV"""
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Review', 'Sentimen', 'Skor Polaritas', 'Total Kata', 'Kata Ditemukan', 'Tingkat Pengenalan'])

                for r in results:
                    writer.writerow([
                        r['review_text'],
                        r['sentiment_label'],
                        r['polarity_score'],
                        r['total_words'],
                        r['words_found'],
                        f"{r['recognition_rate']}%"
                    ])

            self._print(f"✓ Hasil diekspor ke {filename}", Colors.GREEN)
            return True
        except Exception as e:
            self._print(f"✗ Error export CSV: {e}", Colors.RED)
            return False

    def export_to_txt(self, results: List[Dict], filename: str):
        """Export hasil analisis ke file TXT (report lengkap)"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("="*80 + "\n")
                f.write("LAPORAN ANALISIS SENTIMEN\n")
                f.write("="*80 + "\n\n")
                f.write(f"Tanggal: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Total Review: {len(results)}\n\n")

                stats = self.get_statistics(results)
                f.write("STATISTIK\n")
                f.write("-"*80 + "\n")
                f.write(f"Positif: {stats['positif']} ({stats['positif_pct']}%)\n")
                f.write(f"Netral:  {stats['netral']} ({stats['netral_pct']}%)\n")
                f.write(f"Negatif: {stats['negatif']} ({stats['negatif_pct']}%)\n")
                f.write(f"Rata-rata Polaritas: {stats['avg_polarity']}\n\n")

                f.write("="*80 + "\n")
                f.write("DETAIL ANALISIS PER REVIEW\n")
                f.write("="*80 + "\n\n")

                for idx, r in enumerate(results, 1):
                    f.write(f"\nREVIEW #{idx}\n")
                    f.write("-"*80 + "\n")
                    f.write(f"Text: {r['review_text']}\n")
                    f.write(f"Sentimen: {r['sentiment_label'].upper()}\n")
                    f.write(f"Skor: {r['polarity_score']}\n")
                    f.write(f"Perhitungan: {r['calculation_details']}\n")
                    f.write(f"Tingkat Pengenalan: {r['recognition_rate']}%\n")

                    f.write(f"\nKata Positif ({r['positive_count']}): {', '.join(r['positive_words']) if r['positive_words'] else '-'}\n")
                    f.write(f"Kata Negatif ({r['negative_count']}): {', '.join(r['negative_words']) if r['negative_words'] else '-'}\n")
                    f.write("\n")

            self._print(f"✓ Hasil diekspor ke {filename}", Colors.GREEN)
            return True
        except Exception as e:
            self._print(f"✗ Error export TXT: {e}", Colors.RED)
            return False

    def add_word_to_lexicon(self, kata: str, skor: float) -> bool:
        """
        Tambah kata baru ke lexicon

        Args:
            kata: Kata yang akan ditambahkan
            skor: Skor polaritas (-1 sampai +1)

        Returns:
            True jika berhasil, False jika gagal
        """
        try:
            self.lexicon_map[kata.lower()] = skor
            self._save_lexicon()
            self._print(f"✓ Kata '{kata}' ditambahkan dengan skor {skor}", Colors.GREEN)
            return True
        except Exception as e:
            self._print(f"✗ Error menambah kata: {e}", Colors.RED)
            return False

    def update_word_in_lexicon(self, kata: str, skor_baru: float) -> bool:
        """Update skor kata di lexicon"""
        try:
            if kata.lower() in self.lexicon_map:
                self.lexicon_map[kata.lower()] = skor_baru
                self._save_lexicon()
                self._print(f"✓ Kata '{kata}' diupdate dengan skor {skor_baru}", Colors.GREEN)
                return True
            else:
                self._print(f"✗ Kata '{kata}' tidak ditemukan di lexicon", Colors.RED)
                return False
        except Exception as e:
            self._print(f"✗ Error update kata: {e}", Colors.RED)
            return False

    def delete_word_from_lexicon(self, kata: str) -> bool:
        """Hapus kata dari lexicon"""
        try:
            if kata.lower() in self.lexicon_map:
                del self.lexicon_map[kata.lower()]
                self._save_lexicon()
                self._print(f"✓ Kata '{kata}' dihapus dari lexicon", Colors.GREEN)
                return True
            else:
                self._print(f"✗ Kata '{kata}' tidak ditemukan di lexicon", Colors.RED)
                return False
        except Exception as e:
            self._print(f"✗ Error hapus kata: {e}", Colors.RED)
            return False

    def show_lexicon(self):
        """Tampilkan semua kata dalam lexicon"""
        print(f"\n{Colors.BOLD}{'='*80}")
        print(f"LEXICON DATABASE ({len(self.lexicon_map)} kata)")
        print(f"{'='*80}{Colors.END}\n")

        positive = {k: v for k, v in self.lexicon_map.items() if v > 0}
        negative = {k: v for k, v in self.lexicon_map.items() if v < 0}
        neutral = {k: v for k, v in self.lexicon_map.items() if v == 0}

        print(f"{Colors.GREEN}Kata Positif ({len(positive)}):{Colors.END}")
        for kata, skor in sorted(positive.items(), key=lambda x: x[1], reverse=True):
            print(f"  {kata}: +{skor:.2f}")

        print(f"\n{Colors.YELLOW}Kata Netral ({len(neutral)}):{Colors.END}")
        for kata, skor in sorted(neutral.items()):
            print(f"  {kata}: {skor:.2f}")

        print(f"\n{Colors.RED}Kata Negatif ({len(negative)}):{Colors.END}")
        for kata, skor in sorted(negative.items(), key=lambda x: x[1]):
            print(f"  {kata}: {skor:.2f}")

        print(f"\n{Colors.BOLD}{'='*80}{Colors.END}\n")

    def show_reviews_history(self, limit: int = 10):
        """Tampilkan riwayat analisis"""
        if not self.reviews_data:
            print(f"\n{Colors.YELLOW}Belum ada riwayat analisis{Colors.END}\n")
            return

        print(f"\n{Colors.BOLD}{'='*80}")
        print(f"RIWAYAT ANALISIS ({min(limit, len(self.reviews_data))} dari {len(self.reviews_data)} review)")
        print(f"{'='*80}{Colors.END}\n")

        reviews_to_show = self.reviews_data[-limit:]
        reviews_to_show.reverse()

        for idx, review in enumerate(reviews_to_show, 1):
            print(f"\n{idx}. {review['review_text'][:60]}...")
            sentiment_color = {
                'positif': Colors.GREEN,
                'negatif': Colors.RED,
                'netral': Colors.YELLOW
            }
            color = sentiment_color.get(review['sentiment_label'], '')
            print(f"   Sentimen: {color}{review['sentiment_label']}{Colors.END} | Skor: {review['polarity_score']}")
            print(f"   Tanggal: {review.get('timestamp', 'N/A')}")

        print(f"\n{Colors.BOLD}{'='*80}{Colors.END}\n")


def interactive_menu(analyzer: SentimentAnalyzer):
    """Menu interaktif untuk analisis sentimen"""
    while True:
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}")
        print(" MENU ANALISIS SENTIMEN ".center(80))
        print(f"{'='*80}{Colors.END}\n")

        print("1. Analisis Review Tunggal")
        print("2. Analisis Review Batch (Multiple)")
        print("3. Analisis 3 Review Contoh")
        print("4. Lihat Lexicon Database")
        print("5. Tambah Kata ke Lexicon")
        print("6. Update Kata di Lexicon")
        print("7. Hapus Kata dari Lexicon")
        print("8. Lihat Riwayat Analisis")
        print("9. Export Hasil ke File")
        print("0. Keluar")

        choice = input(f"\n{Colors.YELLOW}Pilih menu (0-9): {Colors.END}").strip()

        if choice == '1':
            review = input(f"\n{Colors.CYAN}Masukkan review: {Colors.END}")
            if review.strip():
                result = analyzer.analyze_sentiment(review)
                analyzer.print_analysis(result)

                save = input(f"\n{Colors.YELLOW}Simpan ke file? (y/n): {Colors.END}").lower()
                if save == 'y':
                    analyzer.save_analysis(result)

        elif choice == '2':
            print(f"\n{Colors.CYAN}Masukkan review (ketik 'SELESAI' untuk mengakhiri):{Colors.END}")
            reviews = []
            idx = 1
            while True:
                review = input(f"Review {idx}: ")
                if review.upper() == 'SELESAI':
                    break
                if review.strip():
                    reviews.append(review)
                    idx += 1

            if reviews:
                results = analyzer.analyze_batch(reviews)
                for result in results:
                    analyzer.print_analysis(result)

                stats = analyzer.get_statistics(results)
                analyzer.print_statistics(stats)

                save = input(f"\n{Colors.YELLOW}Simpan semua ke file? (y/n): {Colors.END}").lower()
                if save == 'y':
                    for result in results:
                        analyzer.save_analysis(result)

        elif choice == '3':
            test_reviews = [
                "Saya sangat suka sepatu ini! Warnanya bagus, nyaman dipakai, dan harganya terjangkau. Namun, pengirimannya agak lama.",
                "Sepatu ini tersedia dalam berbagai warna dan ukuran yang sesuai dengan pilihan.",
                "Sepatu ini terasa tidak nyaman, ukurannya terlalu kecil dan bahan yang digunakan tidak berkualitas."
            ]

            results = []
            for idx, review in enumerate(test_reviews, 1):
                print(f"\n{Colors.BOLD}{'#'*80}")
                print(f" REVIEW {idx} ".center(80, '#'))
                print(f"{'#'*80}{Colors.END}")

                result = analyzer.analyze_sentiment(review)
                analyzer.print_analysis(result)
                results.append(result)

                input(f"\n{Colors.YELLOW}Tekan Enter untuk melanjutkan...{Colors.END}")

            stats = analyzer.get_statistics(results)
            analyzer.print_statistics(stats)

            save = input(f"\n{Colors.YELLOW}Simpan semua ke file? (y/n): {Colors.END}").lower()
            if save == 'y':
                for result in results:
                    analyzer.save_analysis(result)

        elif choice == '4':
            analyzer.show_lexicon()

        elif choice == '5':
            kata = input(f"\n{Colors.CYAN}Kata baru: {Colors.END}").strip()
            if kata:
                try:
                    skor = float(input(f"Skor polaritas (-1 sampai +1): "))
                    if -1 <= skor <= 1:
                        analyzer.add_word_to_lexicon(kata, skor)
                    else:
                        print(f"{Colors.RED}Skor harus antara -1 dan +1{Colors.END}")
                except ValueError:
                    print(f"{Colors.RED}Skor harus berupa angka{Colors.END}")

        elif choice == '6':
            kata = input(f"\n{Colors.CYAN}Kata yang akan diupdate: {Colors.END}").strip()
            if kata and kata.lower() in analyzer.lexicon_map:
                try:
                    print(f"Skor saat ini: {analyzer.lexicon_map[kata.lower()]}")
                    skor = float(input(f"Skor baru (-1 sampai +1): "))
                    if -1 <= skor <= 1:
                        analyzer.update_word_in_lexicon(kata, skor)
                    else:
                        print(f"{Colors.RED}Skor harus antara -1 dan +1{Colors.END}")
                except ValueError:
                    print(f"{Colors.RED}Skor harus berupa angka{Colors.END}")
            else:
                print(f"{Colors.RED}Kata tidak ditemukan di lexicon{Colors.END}")

        elif choice == '7':
            kata = input(f"\n{Colors.CYAN}Kata yang akan dihapus: {Colors.END}").strip()
            if kata:
                confirm = input(f"{Colors.YELLOW}Yakin ingin menghapus '{kata}'? (y/n): {Colors.END}").lower()
                if confirm == 'y':
                    analyzer.delete_word_from_lexicon(kata)

        elif choice == '8':
            analyzer.show_reviews_history()

        elif choice == '9':
            if not analyzer.reviews_data:
                print(f"\n{Colors.RED}Tidak ada data untuk diekspor{Colors.END}")
                continue

            print(f"\n{Colors.CYAN}Export Format:{Colors.END}")
            print("1. JSON")
            print("2. CSV")
            print("3. TXT (Report Lengkap)")

            format_choice = input(f"\n{Colors.YELLOW}Pilih format (1-3): {Colors.END}").strip()

            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

            if format_choice == '1':
                filename = f"analisis_sentimen_{timestamp}.json"
                analyzer.export_to_json(analyzer.reviews_data, filename)
            elif format_choice == '2':
                filename = f"analisis_sentimen_{timestamp}.csv"
                analyzer.export_to_csv(analyzer.reviews_data, filename)
            elif format_choice == '3':
                filename = f"analisis_sentimen_{timestamp}.txt"
                analyzer.export_to_txt(analyzer.reviews_data, filename)
            else:
                print(f"{Colors.RED}Format tidak valid{Colors.END}")

        elif choice == '0':
            print(f"\n{Colors.GREEN}Terima kasih telah menggunakan sistem analisis sentimen!{Colors.END}\n")
            break

        else:
            print(f"{Colors.RED}Pilihan tidak valid{Colors.END}")


def main():
    """
    Fungsi utama untuk menjalankan analisis sentimen
    """
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}")
    print(" SISTEM ANALISIS SENTIMEN LEXICON-BASED ".center(80))
    print(" Versi Lokal (Tanpa Database) ".center(80))
    print(f"{'='*80}{Colors.END}\n")

    try:
        analyzer = SentimentAnalyzer(verbose=True)
        interactive_menu(analyzer)
    except Exception as e:
        print(f"\n{Colors.RED}✗ Error inisialisasi: {e}{Colors.END}")
        print(f"\n{Colors.YELLOW}Pastikan:{Colors.END}")
        print("1. Python 3.6+ terinstall")
        print("2. Memiliki akses write ke direktori saat ini")


if __name__ == "__main__":
    """
    INSTALASI:
    Tidak perlu instalasi library tambahan, hanya menggunakan Python standard library!

    CARA MENJALANKAN:
    python sentiment_analysis_local.py

    FITUR:
    - Analisis sentimen single dan batch
    - Manajemen lexicon (CRUD)
    - Export ke JSON, CSV, TXT
    - Statistik lengkap
    - Riwayat analisis
    - Mode interaktif
    - Penyimpanan data lokal (JSON)

    FILE YANG DIBUAT:
    - lexicon_data.json: Database kata dengan skor polaritas
    - reviews_data.json: Riwayat hasil analisis
    - analisis_sentimen_*.json/csv/txt: File export hasil analisis
    """
    main()
