from datetime import datetime

class Member:
  def __init__(self, id=None, username=None, password=None, name=None, email=None, regdate=None):
    self.__id = id
    self.__username = username
    self.__password = password
    self.__name = name
    self.__email = email
    self.__regdate = regdate if regdate else datetime.now()

  def setId(self, id):
    self.__id = id

  def getId(self):
    return self.__id

  def setUsername(self, username):
    self.__username = username
  
  def getUsername(self):
    return self.__username

  def setPassword(self, password):
    self.__password = password

  def getPassword(self):
    return self.__password

  def setName(self, name):
    self.__name = name

  def getName(self):
    return self.__name

  def setEmail(self, email):
    self.__email = email

  def getEmail(self):
    return self.__email

  def setRegdate(self, regdate):
    self.__regdate = regdate

  def getRegdate(self):
    return self.__regdate