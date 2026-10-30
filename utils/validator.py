import re

class Validator:
    @staticmethod
    def regex_validator(pattern , value , error_message):
        if not re.match(pattern , value):
            raise Validator(error_message)
        return value