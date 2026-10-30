from datetime import date

from model.entity.enums.status import Status
from model.entity.enums.gender import Gender

class Member:
    def __init__(self, member_id:int, name:str, family:str, registration_date : date, phone:str, age:int , gender : Gender , status : Status):
        self.__member_id = member_id
        self.__name = name
        self.__family = family
        self.__registration_date = registration_date
        self.__phone = phone
        self.__age = age
        self.__gender = gender
        self.__status = status

        #todo : Getter/Setter/Valiudation
    def get_id(self):
        return self.__member_id
    def get_name(self):
        return self.__name
    def get_family(self):
        return self.__family
    def get_registration_date(self):
        return self.__registration_date
    def get_phone(self):
        return self.__phone
    def get_age(self):
        return self.__age
    def get_gender(self):
        return self.__gender
    def get_status(self):
        return self.__status

    def set_member_id(self, member_id):
        self.__member_id = member_id

    def set_name(self, name):
        self.__name = name

    def set_family(self, family):
        self.__family = family

    def set_registration_date(self, registration_date):
        self.__registration_date = registration_date

    def set_phone(self, phone):
        self.__phone = phone

    def set_age(self, age):
        self.__age = age

    def set_gender(self, gender):
        self.__gender = gender

    def set_status(self, status):
        self.__status = status




    def __repr__(self):
        return f"MEMBER ID : {self.member_id}  , name : {self.name} , family : {self.family} ,  date : {self.registration_date} , phone : {self.phone} , age : {self.age} , gender : {self.gender} , status : {self.status} , gender = {self.gender} , status = {self.status} "
