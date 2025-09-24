class shop:
    def __init__(self,amount):
        self.amount=amount
    def get_amount(self):
        return self.amount
class discount_calculator(shop):
    def __init__(self, amount):
        super().__init__(amount)
        self.discount=0
        self.final_bill=amount
    def cal_discount(self):
        if self.amount>5000:
            self.discount=self.amount*0.20
        elif 2000<=self.amount<=5000:
            self.discount=self.amount*0.10
        else:
            self.discount=0
        self.final_bill=self.amount-self.discount
        return self.final_bill
    def diplay_bill(self):
        print(f"original amount: {self.amount}")
        print(f"discount apllied: {self.discount}")
        print(f"final bill: {self.final_bill}")
amount=float(input("enter shopping ammount:"))
bill=discount_calculator(amount)
bill.cal_discount()
bill.diplay_bill()
print(bill)

        

        
