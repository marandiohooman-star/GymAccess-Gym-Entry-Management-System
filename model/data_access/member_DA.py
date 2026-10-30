import sqlite3
from enum import Enum
from model.entity.enums.gender import Gender
from model.entity.enums.status import Status
from multiprocessing.forkserver import connect_to_new_process

class Member_DA:

    def __init__(self):
        # CONNECT TO DATA BASE
        self.conn = sqlite3.connect("db/gym_db")
        self.cursor = self.conn.cursor()

    def disconnect(self , commit = False):
        if commit:
            self.conn.commit()
        #DISCONNECT
        self.conn.close()

    def save(self , member):
        # SAVE DATA
        self.cursor.execute("INSERT INTO members (NAME , FAMILY , REGISTRATION_DATE , PHONE , AGE , GENDER , STATUS)  VALUES (? , ? , ? , ? , ? , ? , ? )" ,
                       [member.name , member.family , member.registration_date , member.phone , member.age , member.gender.name , member.status.name ])
        self.disconnect(True)

    def update(self , member , member_id):

        self.cursor.execute("UPDATE members set NAME = ? , FAMILY = ? , REGISTRATION_DATE = ? , PHONE = ? , AGE = ? , GENDER = ?, STATUS = ? where member_id = ? ",
                       [member.name , member.family , member.registration_date , member.phone , member.age , member.gender.name , member.status.name , member_id])
        self.disconnect(True)

    def delete_by_id(self, member_id):
        self.cursor.execute("DELETE FROM members where member_id = ?",[member_id])
        self.disconnect(True)

    def get_by_id(self, member_id):
        self.cursor.execute("SELECT * FROM members where member_id = ?",[member_id])
        return self.cursor.fetchone()
        self.conn.close()

    def get_by_name_and_family(self, name, family):
        self.cursor.execute("SELECT * FROM members WHERE name LIKE ?  and family LIKE ?",[name, family])
        return self.cursor.fetchall()
        self.conn.close()

    def find_all(self):
        self.cursor.execute("SELECT * FROM members ORDER BY family , name")
        return self.cursor.fetchall()
        self.conn.close()

    def lock_member(self, member_id):
        self.cursor.execute("update members set STATUS = ? where member_id = ?",["DISABLED" , member_id])
        self.disconnect(True)

    def unlock_member(self, member_id):
        self.cursor.execute("update members set STATUS = ? where member_id = ?",["ENABLE" , member_id])
        self.disconnect(True)

    def VIP_member(self , member_id):
        self.cursor.execute("UPDATE members set STATUS = ? where member_id = ?",["VIP" , member_id])
        self.disconnect(True)