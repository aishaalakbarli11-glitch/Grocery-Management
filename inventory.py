import json
from product import Product

class GroceryManager:
    def __init__(self):
        self.itemsList = []

    def addItem(self, name, quantity, price):
        for item in self.itemsList:
            if item.productName.lower() == name.lower():
                item.productQuantity = item.productQuantity + quantity
                item.productPrice = price
                return "Product quantity updated successfully!"
        
        newProduct = Product(name, quantity, price)
        self.itemsList.append(newProduct)
        return "Product added successfully!"

    def deleteItem(self, name):
        for item in self.itemsList:
            if item.productName.lower() == name.lower():
                self.itemsList.remove(item)
                return True
        return False

    def updateItem(self, name, newQuantity, newPrice):
        for item in self.itemsList:
            if item.productName.lower() == name.lower():
                item.productQuantity = newQuantity
                item.productPrice = newPrice
                return True
        return False

    def searchItem(self, name):
        searchResults = []
        for item in self.itemsList:
            if name.lower() in item.productName.lower():
                searchResults.append(item)
        return searchResults

    def sortItemsByPrice(self, descendingOrder):
        self.itemsList.sort(key=lambda item: item.productPrice, reverse=descendingOrder)

    def getAllItems(self):
        return self.itemsList

    def saveToFile(self):
        temporaryList = []
        for item in self.itemsList:
            temporaryList.append(item.toDictionary())
            
        with open("database.json", "w") as fileObject:
            json.dump(temporaryList, fileObject, indent=4)

    def loadFromFile(self):
        try:
            with open("database.json", "r") as fileObject:
                data = json.load(fileObject)
                self.itemsList = []
                for itemData in data:
                    self.itemsList.append(Product.fromDictionary(itemData))
            return True
        except:
            return False