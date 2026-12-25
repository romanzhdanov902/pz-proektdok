class ContractCalc:
    def __init__(self, customer_name, customer_inn, customer_city, customer_street,
                 contract_type, urgent=False):
        self.customer_name = customer_name
        self.customer_inn = customer_inn
        self.customer_city = customer_city
        self.customer_street = customer_street
        self.contract_type = contract_type  # 1 - повременный, 2 - твёрдая цена, 3 - за лист
        self.urgent = urgent
        self.hours = []
        self.sheets = []
        self.price = 0

    def print_estimate(self):
        total = self.net_total()
        return (self.header()
                + "Без НДС: " + str(round(total, 2)) + " руб.\n"
                + "С НДС: " + str(round(total * 1.2, 2)) + " руб.\n")

    def header(self):
        return ("СМЕТА\n"
                + "Заказчик: " + self.customer_name + " (ИНН " + self.customer_inn + ")\n"
                + "Адрес: " + self.address() + "\n")

    def address(self):
        return self.customer_city + ", " + self.customer_street

    def net_total(self):
        total = 0
        if self.contract_type == 1:
            for h in self.hours:
                total += h[0] * h[1]
        elif self.contract_type == 2:
            total = self.price
        elif self.contract_type == 3:
            for s in self.sheets:
                if s[0] == "АР":
                    total += s[1] * 5000
                elif s[0] == "КР":
                    total += s[1] * 4500
                else:
                    total += s[1] * 4000
        if self.urgent:
            total = total * 1.25
        return total
