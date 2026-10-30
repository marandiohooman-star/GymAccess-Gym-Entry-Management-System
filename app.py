from view.member_view import Member_View
from datetime import date
from model import *
#from controller.member_controller import Member_Controller
from model.entity.enums.status import Status
from model.entity.enums.gender import Gender


#controller = Member_Controller()

#print(controller.save("asghar", "sirtapiyaz", date.today(), "09999960060", 85, Gender.MALE, Status.ENABLE))
#print(controller.update(25 , "bardiyakos khah" , "naderi" , date.today() , "065656665665" , 69 , Gender.MALE , Status.ENABLE))
#print(controller.delete_by_id(25))
#print(controller.get_by_id(2))
#print(controller.get_by_name_and_family("asghar" , "sirtapiyaz"))
#print(controller.find_all())
#print(controller.lock_member(4))
#print(controller.unlock_member(4))
#print(controller.VIP_member(1))


ui = Member_View()

