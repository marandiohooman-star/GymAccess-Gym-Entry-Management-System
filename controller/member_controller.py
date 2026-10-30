from datetime import datetime
from model import *
from utils import Logger

class Member_Controller:

    def __init__(self):
        self.bl = Member_BL()

    def save(self , name, family, registration_date , phone , age, gender , status):
        try:
            member = Member(None, name, family , registration_date , phone, age, gender , status)
            self.bl.save(member)
            Logger.info(f"{member} saved")
            return True , f"member save success : {member}"

        except Exception as e:
            Logger.error(f"member saved error {e}")
            return False , f"member save error : {e}"

    def update(self, member_id, name, family , registration_date, phone, age, gender,status):

        try:
            member = Member(member_id, name, family, registration_date, phone, age, gender, status )
            self.bl.update(member , member_id)
            Logger.info(f"{member} saved")
            return True , f"member update success : {member}"

        except Exception as e:
            Logger.error(f"member update error {e}")
            return False , f"member update error : {e}"

    def delete_by_id(self, member_id):

        try:
            delete_member = self.bl.delete_by_id(member_id)
            Logger.info(f"{member_id} deleted")
            return True , delete_member , f"member delete success : {member_id}"

        except Exception as e:
            Logger.error(f"member delete error {e}")
            return False , f"member delete error : {e}"

    def get_by_id(self, member_id):
        try:
            member_info = self.bl.get_by_id(member_id)
            Logger.info(f"successfully get member by id {member_id} : {member_info}")
            return True , member_info
        except Exception as e:
            return False, f"member get_by_id {member_id}error : {e}"
            Logger.error(f"member get_by_id error {e}")


    def get_by_name_and_family(self, name, family):
        try:
            member_info = self.bl.get_by_name_and_family(name+"%" , family+"%")
            Logger.info(f"successfully get member by name_and_family {name}_{family} : {member_info}")
            return True , member_info
        except Exception as e:
            Logger.error(f"member get_by_name_and_family {name , family} error {e}")
            return False , f"member get_by_name_and_family {name , family} error : {e}"

    def find_all(self):
        try:
            members_info = self.bl.find_all()
            Logger.info(f"successfully find all members")
            return True , members_info
        except Exception as e:
            Logger.error(f"member find_all error {e}")
            return False , f"member find_all error : {e}"

    def lock_member(self, member_id):
        try:
            self.bl.lock_member(member_id)
            Logger.info(f"{member_id} lock_member success : {member_id}")
            return True , "member lock_member success : {member_id}"
        except Exception as e:
            Logger.error(f"member lock_member error {e}")
            return False , f"member lock_member error : {e}"

    def unlock_member(self, member_id):
        try:
            self.bl.unlock_member(member_id)
            Logger.info(f"{member_id} unlock_member success : {member_id}")
            return True , f"member unlock_member success : {member_id}"
        except Exception as e:
            Logger.error(f"member unlock_member error {e}")
            return False , "member unlock_member error : {e}"

    def VIP_member(self, member_id):
        try:
            self.bl.VIP_member(member_id)
            Logger.info(f"{member_id} VIP_member success : {member_id}")
            return True , "member VIP_member success : {member_id}"
        except Exception as e:
            Logger.error(f"member VIP_member error {e}")
            return False , f"member VIP_member error : {e}"

