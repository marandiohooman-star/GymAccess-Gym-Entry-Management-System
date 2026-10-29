from model.data_access.customer_da import CustomerDa

class CustomerBl:
    def __init__(self):
        self.da = CustomerDa()

    def save(self, customer):
        if customer.birth_date.year > 2000:
            self.da.save(customer)
        else:
            raise ValueError("از نظر تجاری امکان ثبت برای شما موجود نیست !")

    def update(self, customer):
        self.da.update(customer)

    def delete_by_id(self, customer_id):
        self.da.delete_by_id(customer_id)

    def find_by_id(self, customer_id):
        return self.da.find_by_id(customer_id)

    def find_by_name_and_family(self, name, family):
        return self.da.find_by_name_and_family(name, family)

    def find_all(self):
        return self.da.find_all()

    def enable_customer(self, customer_id):
        self.da.enable_customer(customer_id)

    def lock_customer(self, customer_id):
        self.da.lock_customer(customer_id)
