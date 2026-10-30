from datetime import date
from model import *
from controller.member_controller import Member_Controller
from model.entity.enums.status import Status
from model.entity.enums.gender import Gender


controller = Member_Controller()

controller.save("asghar" , "sirtapiyaz" , date.today() ,"09999960060" , 85 , Gender.MALE , Status.ENABLE )

