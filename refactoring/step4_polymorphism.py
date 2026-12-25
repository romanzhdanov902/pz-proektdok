from abc import ABC, abstractmethod

VAT_RATE = 0.20
URGENT_FACTOR = 1.25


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


class Pricing(ABC):
    @abstractmethod
    def cost(self, calc):
        ...


class HourlyPricing(Pricing):
    def cost(self, calc):
        return sum(h * rate for h, rate in calc.hours)


class FixedPricing(Pricing):
    def cost(self, calc):
        return calc.price


class PerSheetPricing(Pricing):
    RATES = {"АР": 5000, "КР": 4500}
    DEFAULT = 4000

    def cost(self, calc):
        return sum(n * self.RATES.get(mark, self.DEFAULT) for mark, n in calc.sheets)


PRICINGS = {1: HourlyPricing, 2: FixedPricing, 3: PerSheetPricing}


class ContractCalc:
    def __init__(self, customer_name, customer_inn, customer_city, customer_street,
                 contract_type, urgent=False):
        self.customer = Customer(customer_name, customer_inn, customer_city, customer_street)
        self.pricing = PRICINGS[contract_type]()
        self.urgent = urgent
        self.hours = []
        self.sheets = []
        self.price = 0

    def net_total(self):
        total = self.pricing.cost(self)
        return total * URGENT_FACTOR if self.urgent else total

    def print_estimate(self):
        total = self.net_total()
        return (f"СМЕТА\nЗаказчик: {self.customer.caption()}\n"
                f"Адрес: {self.customer.address()}\n"
                f"Без НДС: {round(total, 2)} руб.\n"
                f"С НДС: {round(total * (1 + VAT_RATE), 2)} руб.\n")
