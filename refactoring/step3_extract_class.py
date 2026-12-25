VAT_RATE = 0.20
URGENT_FACTOR = 1.25
SHEET_RATES = {"АР": 5000, "КР": 4500}
DEFAULT_SHEET_RATE = 4000
HOURLY, FIXED, PER_SHEET = 1, 2, 3


class Customer:
    def __init__(self, name, inn, city, street):
        self.name = name
        self.inn = inn
        self.city = city
        self.street = street

    def address(self):
        return f"{self.city}, {self.street}"

    def caption(self):
        return f"{self.name} (ИНН {self.inn})"


class ContractCalc:
    def __init__(self, customer_name, customer_inn, customer_city, customer_street,
                 contract_type, urgent=False):
        self.customer = Customer(customer_name, customer_inn, customer_city, customer_street)
        self.contract_type = contract_type
        self.urgent = urgent
        self.hours = []
        self.sheets = []
        self.price = 0

    def print_estimate(self):
        total = self.net_total()
        return (f"СМЕТА\nЗаказчик: {self.customer.caption()}\n"
                f"Адрес: {self.customer.address()}\n"
                f"Без НДС: {round(total, 2)} руб.\n"
                f"С НДС: {round(total * (1 + VAT_RATE), 2)} руб.\n")

    def net_total(self):
        total = 0
        if self.contract_type == HOURLY:
            total = sum(h * rate for h, rate in self.hours)
        elif self.contract_type == FIXED:
            total = self.price
        elif self.contract_type == PER_SHEET:
            total = sum(n * SHEET_RATES.get(mark, DEFAULT_SHEET_RATE) for mark, n in self.sheets)
        if self.urgent:
            total *= URGENT_FACTOR
        return total
