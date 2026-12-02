class SalesAnalytics:
    def __init__(self):
        self.total_sales = 0
        self.total_revenue = 0
        self.completed_sales = 0
        self.product_quantities = {}
        self.category_revenue = {}
        self.product_revenue = {}


    def add_sale(self, sale):
        self.total_sales += 1
        if sale.status != "completed":
            return
        self.completed_sales += 1
        revenue = sale.quantity * sale.price
        self.total_revenue += revenue
        self.product_quantities[sale.product] = (
            self.product_quantities.get(sale.product, 0) + sale.quantity
        )
        self.category_revenue[sale.category] = (
            self.category_revenue.get(sale.category, 0) + revenue
        )
        self.product_revenue[sale.product] = (
            self.product_revenue.get(sale.product, 0) + revenue
        )



    def get_average_check(self):
        if self.completed_sales == 0:
            return 0
        return self.total_revenue / self.completed_sales


    def get_most_popular_product(self):
        if not self.product_quantities:
            return None
        return max(self.product_quantities, key=self.product_quantities.get)

    def get_highest_revenue_category(self):
        if not self.category_revenue:
            return None
        return max(self.category_revenue, key=self.category_revenue.get)


    def get_top_5_products(self):
        return sorted(
            self.product_revenue.items(),
            key=lambda item: item[1],
            reverse=True
        )[:5]


    def save_report(self, file_path):
        with open(file_path, "w", encoding="utf-8") as file:
            file.write("========== SALES ANALYTICS ==========\n")
            file.write(f"Total sales: {self.total_sales}\n")
            file.write(f"Total revenue: {self.total_revenue:.2f}\n")
            file.write(f"Average check: {self.get_average_check():.2f}\n\n")
            file.write(
                f"Most popular product: {self.get_most_popular_product()}\n"
            )
            file.write(
                f"Highest revenue category: {self.get_highest_revenue_category()}\n\n"
            )
            file.write("Top 5 products:\n")
            for number, (product, revenue) in enumerate(
                self.get_top_5_products(), start=1
            ):
                file.write(f"{number}. {product} - {revenue:.2f}\n")
            file.write("=====================================\n")



