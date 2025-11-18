from dao.ProductDAO import ProductDAO
from Object.Product import Product

class ProductService:
  def __init__(self):
    self.ProductDAO = ProductDAO()

  def get_all_products(self) -> list[Product]:
    return self.ProductDAO.select_all_products()

  def search_prodcuts(self, keyword: str) -> list[Product]:
    if not keyword:
      print("검색어를 입력해주세요.")
      return []

    return self.ProductDAO.search_products_by_name(keyword)

  def get_product_by_id(self, product_id: int) -> Product:
    return self.ProductDAO.select_product_by_id(product_id)
