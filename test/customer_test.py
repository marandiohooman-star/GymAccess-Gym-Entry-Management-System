from datetime import date
from controller.customer_controller import CustomerController
from model.entity.enums.status import Status



controller = CustomerController()
# controller.save("Ali", "Alipour", date.today(), Status.DISABLED)
# controller.update(8, "Reza", "Alipour", date.today(), Status.DISABLED)
# controller.delete_by_id(7)

# print(controller.find_all())
# print(controller.find_by_id(1))
# print(controller.find_by_name_and_family('a', 'a'))

# controller.lock_customer(4)
# controller.enable_customer(3)


success, result = controller.find_all()

print("Success: {}".format(success))
print("Result: {}".format(result))
