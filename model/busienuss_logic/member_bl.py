from model.data_access.member_DA import Member_DA

class Member_BL:

    def __init__(self):
        self.da = Member_DA()

    def save(self , member):
        if member.age>=18:
            self.da.save(member)
        else:
            raise ValueError("you are under 18")

    def update(self, member , member_id):
        self.da.update(member , member_id)

    def delete_by_id(self, member_id):
        self.da.delete_by_id(member_id)

    def get_by_id(self, member_id):
        return self.da.get_by_id(member_id)

    def get_by_name_and_family(self, name, family):
        return self.da.get_by_name_and_family(name, family)

    def find_all(self):
        return self.da.find_all()

    def lock_member(self, member_id):
        return self.da.lock_member(member_id)

    def unlock_member(self, member_id):
        return self.da.unlock_member(member_id)

    def VIP_member(self, member_id):
        return self.da.VIP_member(member_id)