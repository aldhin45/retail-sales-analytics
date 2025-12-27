import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_large_dataset(num_rows=1000000):
    print(f"Sedang membuat data dummy sebanyak {num_rows} baris dengan simulasi Profit & Rugi...")
    
    # 1. Setup Data Acak
    categories = ['Elektronik', 'Fashion', 'Makanan', 'Otomotif', 'Hobi']
    cities = ['Jakarta', 'Surabaya', 'Bandung', 'Medan', 'Yogyakarta']
    
    # Generate tanggal dalam rentang 1 tahun
    start_date = datetime(2023, 1, 1)
    date_list = [start_date + timedelta(days=x) for x in range(365)]
    
    # 2. Logika Pembuatan Harga & Modal (BAGIAN BARU)
    # Generate Harga Jual (Price)
    prices = np.random.randint(50000, 1500000, num_rows) # Harga 50rb - 1.5jt
    
    # Generate Modal (Cost)
    # Kita buat simulasi:
    # - Kebanyakan untung (modal 60-90% dari harga jual)
    # - Ada sedikit yang rugi/diskon besar (modal > 100% harga jual, faktor sampai 1.05)
    cost_factors = np.random.uniform(0.6, 1.05, num_rows) 
    costs = (prices * cost_factors).astype(int) 

    # 3. Pembuatan Data Frame
    data = {
        'Order_ID': np.arange(1, num_rows + 1),
        'Date': np.random.choice(date_list, num_rows),
        'Category': np.random.choice(categories, num_rows),
        'City': np.random.choice(cities, num_rows),
        'Quantity': np.random.randint(1, 10, num_rows),
        'Price_Per_Unit': prices,   # Nama kolom diganti agar jelas
        'Cost_Per_Unit': costs      # Kolom baru untuk modal
    }
    
    df = pd.DataFrame(data)
    
    # 4. Simpan ke CSV
    print("Menyimpan ke CSV (Mungkin butuh waktu beberapa detik)...")
    df.to_csv('big_sales_data.csv', index=False)
    print("Selesai! File 'big_sales_data.csv' sekarang memiliki data Modal & Harga.")

if __name__ == "__main__":
    generate_large_dataset()