class Product:
    def __init__(self, productName, productQuantity, productPrice):
        self.productName = productName
        self.productQuantity = productQuantity
        self.productPrice = productPrice
    
    def toDictionary(self):
        return {
            "productName": self.productName,
            "productQuantity": self.productQuantity,
            "productPrice": self.productPrice
        }
    
    @staticmethod
    def fromDictionary(data):
        return Product(data["productName"], data["productQuantity"], data["productPrice"])