from fastapi import FastAPI
app=FastAPI()
import mysql.connector
from datetime import date
mydb=mysql.connector.connect(
    host = "eyua3p.h.filess.io",
    database = "bill_dullreport",
    port = "61002",
    user = "bill_dullreport",
    password = "b6de608c9e7a8d7d7f9ff8fc7c0ffe242f06e466"
    
)
mycursor=mydb.cursor()
@app.post("/insert/")
def insert(spr:int,name:str,dept:str,year:int,phn:int,tf:int,mtf:int,bf:int,hf:int,mf:int):
    sql = "insert into student_details values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
    val = (spr,name,dept,year,phn,tf,mtf,bf,hf,mf)
    mycursor.execute(sql, val)
    mydb.commit()
    return{"message":"Inserted"}
@app.put("/update_dpt/")
def update_dpt(spr:int,dept:str):
    a = "update student_details set dept=%s where spr=%s;"
    b = (dept,spr)
    mycursor.execute(a, b)
    mydb.commit()
    return {"Message": "dept updated"}
@app.put("/update_year/")
def update_year(spr:int,year:int):
    a = "update student_details set year=%s where spr=%s;"
    b = (year,spr)
    mycursor.execute(a, b)
    mydb.commit()
    return {"Message": "year updated"}
@app.put("/update_phn/")
def update_phn(spr:int,phn:int):
    a = "update student_details set phn=%s where spr=%s;"
    b = (phn,spr)
    mycursor.execute(a, b)
    mydb.commit()
    return {"Message": "phn updated"}
@app.put("/update_tf/")
def update_tf(spr:int,tf:int):
    a = "update student_details set tution_fee=%s where spr=%s;"
    b = (tf,spr)
    mycursor.execute(a, b)
    mydb.commit()
    return {"Message": "tf updated"}
@app.put("/update_mtf/")
def update_tf(spr:int,mtf:int):
    a = "update student_details set maintenance_fee=%s where spr=%s;"
    b = (mtf,spr)
    mycursor.execute(a, b)
    mydb.commit()
    return {"Message": "mtf updated"}
@app.put("/update_bf/")
def update_bf(spr:int,bf:int):
    a = "update student_details set bus_fee=%s where spr=%s;"
    b = (bf,spr)
    mycursor.execute(a, b)
    mydb.commit()
    return {"Message": "bf updated"}
@app.put("/update_hf/")
def update_hf(spr:int,hf:int):
    a = "update student_details set hostel_fees=%s where spr=%s;"
    b = (hf,spr)
    mycursor.execute(a, b)
    mydb.commit()
    return {"Message": "hf updated"}
@app.put("/update_mf/")
def update_mf(spr:int,mf:int):
    a = "update student_details set mess_fees=%s where spr=%s;"
    b = (mf,spr)
    mycursor.execute(a, b)
    mydb.commit()
    return {"Message": "mf updated"}
@app.delete("/delete/")
def delete(spr:int):
    y = (spr,)
    x = "delete from student_details where spr=%s;"
    mycursor.execute(x,y)
    mydb.commit()
    return{"Message":"Deleted successfully"}
@app.post("/insert_fd/")
def insert_fd(spr:int,bill_date:date,details:str,amount:int):
    x="insert into fees_details(spr,bill_date,details,amount) values(%s,%s,%s,%s);"
    y=(spr,bill_date,details,amount)
    mycursor.execute(x,y)
    mydb.commit()
    return{"Message":"Inserted successfully"}
@app.get("/show/")
def show(sd_or_fd:str):
    if sd_or_fd=="sd":
        y="select*from student_details;"
        mycursor.execute(y)
        myresult=mycursor.fetchall()
        return{"details":myresult}
    elif sd_or_fd=="fd":
        mycursor.execute("select*from fees_details;")
        myresult = mycursor.fetchall()
        return {"details": myresult}
@app.get("/select/")
def select(spr:int):
    x=" select student_details.spr,student_details.name,student_details.dept,student_details.year,student_details.phn,student_details.tution_fee,student_details.maintenance_fee,student_details.bus_fee,student_details.hostel_fees,student_details.mess_fees,fees_details.bill_date,fees_details.details,fees_details.amount from student_details inner join fees_details on student_details.spr=fees_details.spr WHERE student_details.spr=%s group by student_details.spr,student_details.name,student_details.dept,student_details.year,student_details.phn,student_details.tution_fee,student_details.maintenance_fee,student_details.bus_fee,student_details.hostel_fees,student_details.mess_fees,fees_details.bill_date,fees_details.details,fees_details.amount ;"
    b=(spr,)
    mycursor.execute(x,b)
    myresult = mycursor.fetchall()
    return{"Result":myresult}
@app.get("/select_2/")
def select_2(sdate:date,edate:date):
    x=" select student_details.spr,student_details.name,student_details.dept,student_details.year,student_details.phn,student_details.tution_fee,student_details.maintenance_fee,student_details.bus_fee,student_details.hostel_fees,student_details.mess_fees,fees_details.bill_date,fees_details.details,fees_details.amount from student_details inner join fees_details on student_details.spr=fees_details.spr WHERE fees_details.bill_date BETWEEN %s AND %s group by student_details.spr,student_details.name,student_details.dept,student_details.year,student_details.phn,student_details.tution_fee,student_details.maintenance_fee,student_details.bus_fee,student_details.hostel_fees,student_details.mess_fees,fees_details.bill_date,fees_details.details,fees_details.amount ORDER BY fees_details.bill_date ;"
    b=(sdate,edate)
    mycursor.execute(x,b)
    myresult = mycursor.fetchall()
    return{"Result":myresult}
@app.get("/balance/")
def balance(spr:int):
    x = " select student_details.spr,student_details.name,student_details.dept,student_details.year,student_details.phn,sum(student_details.tution_fee+student_details.maintenance_fee+student_details.bus_fee+student_details.hostel_fees+student_details.mess_fees) as Total,fees_details.bill_date,fees_details.details,sum(fees_details.amount) as paid,(sum(student_details.tution_fee+student_details.maintenance_fee+student_details.bus_fee+student_details.hostel_fees+student_details.mess_fees)-sum(fees_details.amount))as balance from student_details inner join fees_details on student_details.spr=fees_details.spr WHERE student_details.spr=%s group by student_details.spr,student_details.name,student_details.dept,student_details.year,student_details.phn,fees_details.bill_date,fees_details.details ;"
    b = (spr,)
    mycursor.execute(x, b)
    myresult = mycursor.fetchall()
    return {"Result":myresult}
