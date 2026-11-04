class Product:
    count=0
    def __init__(self,name, price):
        self.name=name
        self.price=price
        Product.count+=1

    def get_info(self):
        print(f"price of {self.name} is rs.{self.price}")

    @classmethod
    def get_count(cls):
        print(f"total product in store={cls.count}")

    @staticmethod
    def cal_discount(price, discount):
        print(f"discounted price ={price-{price*discount/100}}")


p1=Product("phone",10_000)
p2=Product("laptop",40_000)

p1.cal_discount(p1.price,12)
    