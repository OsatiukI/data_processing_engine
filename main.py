from generators.sales_generator import read_sales
from models.sale import Sale
from services.analytics import SalesAnalytics


def main():
    analytics = SalesAnalytics()
    for batch in read_sales("data/sales.csv"):
        for row in batch:
            try:
                sale = Sale(row)
                analytics.add_sale(sale)
            except ValueError as error:
                print(f"Ошибка в данных: {error}")
    analytics.save_report("reports/sales_report.txt")
    print("Обработка завершена.")
    print("Всего попыток:", Sale.total_attempts)
    print("Успешно создано заказов:", Sale.successful_creations)
    print("Всего продаж:", analytics.total_sales)
    print("Общая выручка:", analytics.total_revenue)
    print("Средний чек:", analytics.get_average_check())
    print("Самый популярный товар:", analytics.get_most_popular_product())
    print("Самая прибыльная категория:", analytics.get_highest_revenue_category())
    print("Топ-5 товаров:", analytics.get_top_5_products())
    print("Отчёт сохранён: reports/sales_report.txt")


if __name__ == "__main__":
    main()

