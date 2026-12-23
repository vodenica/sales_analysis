# sales_data.py
# Weekly sales data: [Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday]


# Funkcija za izračunavanje ukupne vrednosti svih prodaja
def total_sales(data):
    # Vraća zbir svih vrednosti u listi podataka
    return sum(data)


# Funkcija za izračunavanje prosečne vrednosti prodaje
def average_sales(data):
    # Vraća ukupnu prodaju podeljenu brojem dana
    return sum(data) / len(data)


sales_data = [230, 200, 310, 290, 400, 150, 180]
print(f"Sales data for the week: {sales_data}")
# Poziv funkcije total_sales i ispis ukupne vrednosti prodaje
print(f"Total sales: {total_sales(sales_data)}")
# Poziv funkcije average_sales i ispis prosečne vrednosti prodaje
print(f"Average sales: {average_sales(sales_data):.2f}")
