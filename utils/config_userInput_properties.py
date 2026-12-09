import configparser

config = configparser.RawConfigParser()
config.read("./Configurations/UserInputs.ini")


class ReadConfigUserInput():

    def getURL(self):
        return config.get("Environment", "qa")

    def getEmail(self):
        return config.get("Login Details", "email")

    def getPassword(self):
        return config.get("Login Details", "password")

