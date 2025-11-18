from datetime import datetime

class Product:
  def __init__(self, id=None, name=None, price=None, stock=0, created_at=None):
    self.__id = id
    self.__name = name
    self.__price = price
    self.__stock = stock
    self.__created_at = created_at if created_at else datetime.now()

  def setID(self, id):
    self.__id = id

  def getId(self):
    return self.__id

  def setName(self, name):
    self.__name = name

  def getName(self):
    return self.__name

  def setPrice(self, price):
    self.__price = price

  def getPrice(self):
    return self.__price

  def setStock(self, stock):
    self.__stock = stock

  def getStock(self):
    return self.__stock

  def setCreatedAt(self, created_at):
    self.__created_at = created_at

  def getCreatedAt(self):
    return self.__created_at