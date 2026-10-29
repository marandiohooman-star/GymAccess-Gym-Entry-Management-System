import sqlite3


class CustomerDa:
    def __init__(self):
        self.connection = sqlite3.connect("./db/store_db")
        self.cursor = self.connection.cursor()

    def disconnect(self, commit=False):
        if commit:
            self.connection.commit()
        self.connection.close()

    def save(self, customer):
        self.cursor.execute(
            "INSERT INTO CUSTOMERS (NAME, FAMILY, BIRTH_DATE, STATUS) VALUES (?, ?, ?, ?)",
            [customer.name, customer.family, customer.birth_date, customer.status.name]
        )
        self.disconnect(True)

    def update(self, customer):
        self.cursor.execute(
            "UPDATE CUSTOMERS SET NAME=?, FAMILY=?, BIRTH_DATE=?, STATUS=? WHERE CUSTOMER_ID=?",
            [customer.name, customer.family, customer.birth_date, customer.status.name, customer.customer_id]
        )
        self.disconnect(True)

    def delete_by_id(self, customer_id):
        self.cursor.execute(
            "DELETE FROM customers WHERE customer_id=?",
            [customer_id]
        )
        self.disconnect(True)

    def find_by_id(self, customer_id):
        self.cursor.execute(
            "SELECT * FROM customers WHERE customer_id=?",
            [customer_id]
        )
        customer = self.cursor.fetchone()
        self.disconnect()
        return customer

    def find_by_name_and_family(self, name, family):
        self.cursor.execute(
            "SELECT * FROM customers WHERE name LIKE ? AND family LIKE ?",
            [name, family]
        )
        customer = self.cursor.fetchall()
        self.disconnect()
        return customer

    def find_all(self):
        self.cursor.execute("SELECT * FROM customers ORDER BY family, name")
        customer = self.cursor.fetchall()
        self.disconnect()
        return customer

    def enable_customer(self, customer_id):
        self.cursor.execute(
            "UPDATE CUSTOMERS SET STATUS='ENABLED' WHERE CUSTOMER_ID=?",
            [customer_id]
        )
        self.disconnect(True)

    def lock_customer(self, customer_id):
        self.cursor.execute(
            "UPDATE CUSTOMERS SET STATUS='LOCKED' WHERE CUSTOMER_ID=?",
            [customer_id]
        )
        self.disconnect(True)
