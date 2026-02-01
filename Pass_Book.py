import mysql.connector as sql
import datetime
import os

# MySQL connection
con = sql.connect(
    host="localhost",
    user="root",
    password="12345",
    database="imr"
)

cur = con.cursor()

def withdraw_passbook():
    now=datetime.datetime.now()
    a=input("Enter Database name in which table exists: ")
    cur.execute(f"Use {a}")
    cur.execute("""
                Select ifnull(Sum(Amount),0) from Passbook 
                where Debit='D'
                """)
    Total_debit=cur.fetchall()
    cur.execute("""
                Select ifnull(sum(amount),0) from Passbook
                where Credit='C'
                """)
    Total_credit=cur.fetchall()

    balance=sum(x[0] for x in Total_credit)-sum(x[0] for x in Total_debit)

    x=int(input("Enter the Amount to withdraw: "))
    if balance<x:
        print("Insufficient fund\n Exiting")
        return
     
    
    cur.execute("""
                   select ifnull(max(id),0) from Passbook
                """)
    i=cur.fetchall()[0][0]

    with open(f'd:/Personal/OPERATING_SYSTEM/Passbook_statements/{str(i+1)}.txt',"w") as File:
          File.write(f"{i+1} {x} D 0 {now}")
    sql1="Insert into Passbook (id,Amount,Debit,Credit,Time) Values (%s,%s,%s,%s,%s)"

    values=(i+1,x,"D",0,now)

    cur.execute(sql1,values)
    con.commit()
    print(f"{x}:Amount Withdrwan Successfully")
    cur.close()
def deposit_passbook():
    now=datetime.datetime.now()
    a=input("Enter Database name to use: ")
    cur.execute(f"use {a}")

    x=input("Enter the amount to Deposit: ")

    cur.execute("""
                 Select ifnull(max(id),0) from Passbook
                """)
    i=cur.fetchall()[0][0]

    with open(f"d:/Personal/OPERATING_SYSTEM/Passbook_statements/{str(i+1)}.txt","w") as File:
         File.write(f"{i+1} 0 D {x} {now}")

    sql1="Insert into Passbook (id,Amount,Debit,Credit,Time) Values (%s,%s,%s,%s,%s)"

    values=(i+1,x,0,"C",now)

    cur.execute(sql1,values)

    con.commit()
    print(f"{x}:Amount Deposited Succesfully")
    cur.close()

def Balance_check():
    a=input("Enter Database name in which table exists: ")
    cur.execute(f"Use {a}")
    cur.execute("""
                Select ifnull(Sum(Amount),0) from Passbook 
                where Debit='D'
                """)
    Total_debit=cur.fetchall()
    cur.execute("""
                Select ifnull(sum(amount),0) from Passbook
                where Credit='C'
                """)
    Total_credit=cur.fetchall()

    balance=sum(x[0] for x in Total_credit)-sum(x[0] for x in Total_debit)
    print(f"Your Current Balance is: {balance}")

