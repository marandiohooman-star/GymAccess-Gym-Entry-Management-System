from datetime import date

from model.entity.enums.status import Status


class Customer:
    def __init__(self, customer_id: int, name: str, family: str, birth_date: date, status: Status):
        self.customer_id = customer_id
        self.name = name
        self.family = family
        self.birth_date = birth_date
        self.status = status

    # todo : Getter/Setter

    def __repr__(self):
        return f"Customer({self.customer_id}, {self.name}, {self.family}, {self.birth_date}, {self.status})"
