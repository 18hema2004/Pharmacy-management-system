from pymysql import*
from tabulate import*
class admin:
    def __init__(self):
        self.con=connect(host="localhost",user="root",password="mysql1874",database="pharmacy")
        print("Pharmacy Management System")
        c=self.con.cursor()
    def login(self,name,password):
        q="select*from login where username='{0}' and password='{1}'".format(name,password)
        c=self.con.cursor()
        c.execute(q)
        data=c.fetchall()
        count=len(data)
        return count
    def addmed(self,medname,category,price,quantity,expdate):
        q="insert into medicine(medicine_name,category,price,quantity,expiry_date)values('{0}','{1}',{2},{3},'{4}')".format(medname,category,price,quantity,expdate)
        c=self.con.cursor()
        res=c.execute(q)
        self.con.commit()
        print("Medicine Added" if res==1 else "Medicine Not Added")
    def viewmed(self):
        q="select*from medicine"
        c=self.con.cursor()
        c.execute(q)
        data=c.fetchall()
        header=["MED ID","MEDICINE NAME","CATEGORY","PRICE","QUANTITY","EXPIRY DATE"]
        print(tabulate(data,header,tablefmt="rounded_outline"))
    def updatemed(self,id,newmed):
        q="update medicine set medicine_name='{1}'where medicine_id={0}".format(id,newmed)
        c=self.con.cursor()
        res=c.execute(q)
        self.con.commit()
        print("Medicine Updated" if res==1 else "Medicine Not updated")
    def removemed(self,id):
        q="delete from medicine where medicine_id={0}".format(id)
        c=self.con.cursor()
        res=c.execute(q)
        self.con.commit()
        print("Medicine Removed" if res==1 else "Medicine Not Removed")
    def viewcustomer(self):
        q="select*from customers"
        c=self.con.cursor()
        c.execute(q)
        data=c.fetchall()
        header=["CUSTOMER ID","CUSTOMER NAME","EMAIL","PHONE","PASSWORD","ADDRESS"]
        print(tabulate(data,header,tablefmt="rounded_outline"))
    def vieworder(self):
        q="select*from orders"
        c=self.con.cursor()
        c.execute(q)
        data=c.fetchall()
        header=["ORDER ID","CUSTOMER ID","MEDICINE ID","MEDICINE NAME","QUANTITY","PRICE","TOTAL AMOUNT","ORDER DATE","STATUS"]
        print(tabulate(data,header,tablefmt="rounded_outline"))
    