from Object.Product import Product

class ProductDTO:
  @staticmethod
  def to_object(data: dict) -> Product:
    if not data:
      return None

    return Product(
      id = data.get('id'),
      name = data.get('name'),
      price = data.get('price'),
      stock = data.get('stock'),
      created_at = data.get('created_at')
    )

  @staticmethod
  def to_tuple(product: Product) -> tuple:
    return (
      product.getName(),
      product.getPrice(),
      product.getStock()
    )