from admin import*
from customer import*
import stdiomask
try:
    opt=int(input("1.Admin,2.Customer:\n"))
    if opt==1:
        a=admin()
        name=input("enter the name:")
        password=stdiomask.getpass("enter the password:",mask="*")
        count=a.login(name,password)
        if count==1:
            while True:
                option=int(input("1.add medicine,2.view medicine,3.update medicine,4.remove medicine,5.view customer,6.View Orders,7.exit:\n"))
                if option==1:
                    medname=input("enter the medicine name:")
                    category=input("enter the medicine category:")
                    price=int(input("enter the price of the medicine:"))
                    quantity=int(input("enter the quantity of the medicine:"))
                    expdate=input("enter the expiry date of the medicine(YYYY-MM-DD):")
                    a.addmed(medname,category,price,quantity,expdate)
                elif option==2:
                    a.viewmed()
                elif option==3:
                    id=int(input("enter the medicine id to update:"))
                    newmed=input("enter the new name of the medicine:")
                    a.updatemed(id,newmed)
                elif option==4:
                    id=int(input("enter the medicine id to update:"))
                    a.removemed(id)
                elif option==5:
                    a.viewcustomer() 
                elif option==6:
                    a.vieworder()
                elif option==7:
                    print("Exit!!")
                    break
                else:
                    print("Invalid option")
        else:
            print("invalid admin name and password") 
            print("try again")
    elif opt==2:
        option=int(input("1.register,2.login"))
        c=customer()
        c.con.cursor()
        if option==1:
            cname=input("enter your name:")
            email=input("enter your email id:")
            phone=int(input("enter the mobile no:"))
            password=input("enter the password:")
            address=input("enter your address:")
            c.register(cname,email,phone,password,address)
        elif option==2:
            try:
                email=input("enter your email id:")
                password=stdiomask.getpass("enter the password:",mask="*")
                count=c.login(email,password)
            except:
                print("please enter the correct mail id and password:")
            if count==1:
                customerid = c.getcustomerid(email)
                while True:
                    option=int(input("1.view medicine,2.Order medicine,3.Exit"))
                    if option==1:
                        c.viewmed()
                    elif option==2:
                        c.viewmed()
                        medname=input("enter the medicine Name:")
                        quantity=int(input("enter the quantity :"))
                        c.ordermed(customerid,medname,quantity)
                    elif option==3:
                        print("Exit!!")
                        break
                    else:
                        print("Invalid option")
                
        else:
            print("invalid")
    else:
        print("invalid")
        
        
except Exception as e:
    print(e)

            
