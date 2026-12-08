import configparser

config = configparser.RawConfigParser()
config.read("./Configurations/UserInputs.ini")


class ReadConfigUserInput():

    def getURL(self):
        return config.get("Environment", "qa")
