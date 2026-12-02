from generators.sales_generator import read_sales
for number, batch in enumerate(read_sales("data/sales.csv"), start=1):
    print(f"Партия №{number}: {len(batch)} строк")
