from datetime import datetime

from model import *
from utils import Logger

class CustomerController:
    def __init__(self):
        self.bl =  customer_bl = CustomerBl()

    def save(self, name, family, birth_date, status):
        try:
            birth_date = datetime.strptime(birth_date, "%Y-%m-%d")
            customer = Customer(None, name, family, birth_date, status)
            self.bl.save(customer)
            Logger.info(f"{customer} Saved")
            return True, f"{customer} Saved"
        except Exception as e:
            Logger.error(f"Customer Save error {e}")
            return False, f"Customer Save error {e}"

    def update(self, customer_id,name, family, birth_date, status):
        try:
            birth_date = datetime.strptime(birth_date, "%Y-%m-%d")
            customer = Customer(customer_id, name, family, birth_date, status)
            self.bl.update(customer)
            Logger.info(f"{customer} Updated")
            return True, f"{customer} Updated"
        except Exception as e:
            Logger.error(f"Customer Update error {e}")
            return False, f"Customer Update error {e}"

    def delete_by_id(self, customer_id):
        try:
            self.bl.delete_by_id(customer_id)
            Logger.info(f"{customer_id} Deleted")
            return True, f"{customer_id} Deleted"
        except Exception as e:
            Logger.error(f"Customer Delete error {e}")
            return False, f"Customer Delete error {e}"

    def find_by_id(self, customer_id):
        try:
            customer = self.bl.find_by_id(customer_id)
            Logger.info(f"FindByID: {customer_id}")
            return True, customer
        except Exception as e:
            Logger.error(f"Customer FindByID: {customer_id} error {e}")
            return False, f"FindByID: {customer_id} error {e}"

    def find_by_name_and_family(self, name, family):
        try:
            customer_list = self.bl.find_by_name_and_family(name+"%", family+"%")
            Logger.info(f"FindByNameAndFamily: {name} ,{family}")
            return True, customer_list
        except Exception as e:
            Logger.error(f"FindByNameAndFamily: {name} ,{family} error {e}")
            return False, f"FindByNameAndFamily: {name} ,{family} error {e}"

    def find_all(self):
        try:

            customer_list = self.bl.find_all()
            Logger.info(f"FindAll")
            return True, customer_list
        except Exception as e:
            Logger.error(f"FindAll: error {e}")
            return False, f"FindAll: error {e}"

    def enable_customer(self, customer_id):
        try:
            self.bl.enable_customer(customer_id)
            Logger.info(f"{customer_id} Enabled")
            return True, f"{customer_id} Enabled"
        except Exception as e:
            Logger.error(f"Customer Enable error {e}")
            return False, f"Customer Enable error {e}"

    def lock_customer(self, customer_id):
        try:
            self.bl.lock_customer(customer_id)
            Logger.info(f"{customer_id} Lock")
            return True, f"{customer_id} Lock"
        except Exception as e:
            Logger.error(f"Customer Lock error {e}")
            return False, f"Customer Lock error {e}"


