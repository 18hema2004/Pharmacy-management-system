from pymysql import*
from tabulate import*
class customer:
    def __init__(self):
        self.con=connect(host="localhost",user="root",password="mysql1874",database="pharmacy")
        print("Pharmacy Management System")
        c=self.con.cursor()
    def register(self,cname,email,phone,password,address):
        q="insert into customers(customer_name,email,phone,password,address) values('{0}','{1}',{2},'{3}','{4}')".format(cname,email,phone,password,address)
        c=self.con.cursor()
        res=c.execute(q)
        self.con.commit()
        print("Customer Added" if res==1 else "Customer Not Added")
    def login(self,email,password):
        q="select*from customers where email='{0}'and password='{1}'".format(email,password)
        c=self.con.cursor()
        c.execute(q)
        data=c.fetchall()
        count=len(data)
        return(count)
    def viewmed(self):
        q="select*from medicine"
        c=self.con.cursor()
        c.execute(q)
        data=c.fetchall()
        header=["MED ID","MEDICINE NAME","CATEGORY","PRICE","QUANTITY","EXPIRY DATE"]
        print(tabulate(data,header,tablefmt="rounded_outline"))
    def ordermed(self,customerid,medname,quantity):
        c = self.con.cursor()
        try:
            q = "select*from medicine where medicine_name='{0}'".format(medname)
            c.execute(q)
            data = c.fetchone()
            if data:
                medid = data[0]
                price = data[3]
                stock = data[4]
                if quantity <= 0:
                    print("Enter a valid quantity")
                elif quantity <= stock:
                    total = price * quantity
                    q="insert into orders(customer_id,medicine_id,medicine_name,quantity,price,total_amount) values({0},{1},'{2}',{3},{4},{5})".format(customerid,medid,medname,quantity,price,total)
                    c.execute(q)
                    q="update medicine set quantity=quantity-{0} where medicine_id={1}".format(quantity,medid)
                    c.execute(q)
                    self.con.commit()
                    print("Order Placed Successfully!")
                    print("Medicine Name:", medname)
                    print("Quantity:", quantity)
                    print("Price:", price)
                    print("Total Amount:", total)
                    print("Remaining Stock:", stock - quantity)

                else:
                    print("Insufficient Stock!")
                    print("Available Quantity:", stock)

            else:
                print("Medicine Not Found!")

        except Exception as e:
            self.con.rollback()
            print("Order Failed:", e)

        finally:
            c.close()
    def getcustomerid(self, email):
        c = self.con.cursor()
        q = "select customer_id from customers where email='{0}'".format(email)
        c.execute(q)
        data = c.fetchone()
        return data[0]