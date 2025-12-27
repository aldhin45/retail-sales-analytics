import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# 1. Load Data
print("Membaca dataset...")
df = pd.read_csv('big_sales_data.csv', parse_dates=['Date'])

# --- FEATURE ENGINEERING (Menghitung Kolom Baru) ---
# Total Omzet
df['Total_Sales'] = df['Quantity'] * df['Price_Per_Unit']
# Total Modal
df['Total_Cost'] = df['Quantity'] * df['Cost_Per_Unit']
# Total Untung (Bisa minus jika rugi)
df['Total_Profit'] = df['Total_Sales'] - df['Total_Cost']

print("Kalkulasi selesai. Contoh data:")
print(df[['Date', 'Total_Sales', 'Total_Cost', 'Total_Profit']].head())
print("-" * 30)

# --- ANALISIS: Grouping per Bulan ---
df['Month'] = df['Date'].dt.to_period('M')
monthly_summary = df.groupby('Month')[['Total_Sales', 'Total_Profit']].sum()

# --- VISUALISASI LANJUTAN (Grouped Bar Chart) ---
plt.figure(figsize=(14, 7))

months = monthly_summary.index.astype(str)
sales = monthly_summary['Total_Sales']
profit = monthly_summary['Total_Profit']

# Mengatur posisi bar agar berdampingan
x = range(len(months))
width = 0.4 # Lebar bar

# Bar 1: Sales (Omzet) - Warna Biru
plt.bar([i - width/2 for i in x], sales, width, label='Omzet (Revenue)', color='#3498db')
# Bar 2: Profit (Untung) - Warna Hijau
plt.bar([i + width/2 for i in x], profit, width, label='Keuntungan Bersih (Profit)', color='#2ecc71')

# Mempercantik Grafik
plt.title('Perbandingan Omzet vs Keuntungan Bersih (Financial Dashboard)', fontsize=16)
plt.xlabel('Bulan', fontsize=12)
plt.ylabel('Nilai (Rupiah)', fontsize=12)
plt.xticks(x, months, rotation=45)
plt.legend() # Menampilkan keterangan warna (Legenda)
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Format angka sumbu Y menjadi 'Miliar' (B) agar rapi
def formater_uang(x, pos):
    return f'Rp {x*1e-9:.1f} M'

plt.gca().yaxis.set_major_formatter(ticker.FuncFormatter(formater_uang))

plt.tight_layout()
plt.savefig('financial_report.png')
print("Grafik disimpan sebagai 'financial_report.png'")
plt.show()

# --- BONUS INFO TEKS ---
total_omzet = df['Total_Sales'].sum()
total_profit = df['Total_Profit'].sum()
margin = (total_profit / total_omzet) * 100

print(f"\n=== LAPORAN AKHIR TAHUN ===")
print(f"Total Omzet  : Rp {total_omzet:,.0f}")
print(f"Total Profit : Rp {total_profit:,.0f}")
print(f"Margin Profit: {margin:.2f}%")