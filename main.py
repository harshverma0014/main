import pymysql as sql
import streamlit as st
from defe import home,ins,dis,update,find,delete,load
import time as t




@st.dialog("connection")
def con():
 n=st.text_input("enter name")
 p=st.text_input("enter pass" ,type="password")
 if st.button("connect"):
  try:
    db=sql.connect(
        host="localhost",
        port=3306,
        user=n,
        password=p,
        database='testyo' ,
        cursorclass=sql.cursors.DictCursor
    )  
    # smt=db.cursor
    st.session_state.connect=True
    st.session_state.data=db
    st.success("connected to database successfully")    
    st.rerun()
    
  except Exception as e:
    st.error("wrong username or password")



@st.dialog("delete confirmation")
def dele(id,a,z):
    try:
     if st.button("yes delete"):
       q=f"delete from new_table where id={id}"
       smt.execute(q)
       db.commit()
       load(a,z)       
       st.rerun()
    except Exception as e:
        st.error(e)


@st.dialog("update confirmation")
def up(em,dob,eg,ec,es,en,id,a,z):
    try:
     if st.button("yes update"):
        q=f"update new_table set name='{em}', dob='{dob}', gender='{eg}', city='{ec}', salary='{es}' where id={id}"
        smt.execute(q) 
        db.commit()
        load(a,z)
        
        st.rerun()
       
    except Exception as e:
        st.error(e)



@st.dialog("Employee Record :-")
def fin(record):
    try:
        st.write("Employee id :",record['id'])
        st.write(" Employee Name :",record['name'])
        st.write(" Employee date of birth :",record['dob'])
        st.write(" Employee gender :",record['gender']) 
        st.write(" Employee city :",record['city'])
        st.write(" Employee salary :",record['salary'])
        st.write(" Employee phone number :",record['mobileno.'])
        st.success("Employee record found successfully....")
        if st.button("ok"):
            st.session_state.employeeid = ''
            st.rerun()
    except Exception as e:
        st.error(e)




try:

 if "connect" not in st.session_state:
    st.session_state.connect=False

 if not st.session_state.connect:
    con()

 if st.session_state.connect:
    db=st.session_state.data
    smt=db.cursor()
    
    work=st.sidebar.radio("select your work",["0]Home","1] Insert New Employee","2] Display all Employees","3] Update Employee","4] Find Employee","5] Delete Employee"])



# home ------------------------------------------------------------------------------------------------------------------------
    if work=="0]Home":
        
        home(con)




# insert--------------------------------------------------------------------------------------------------------------------------
    
    if work=="1] Insert New Employee":
     ins(smt)
    
    

# display --------------------------------------------------------------------------------------------------------------------------
    elif work=="2] Display all Employees":
     dis(smt)


# update --------------------------------------------------------------------------------------------------------------------------
    elif work=="3] Update Employee":
     update(smt,up)


# find --------------------------------------------------------------------------------------------------------------------------
    elif work=="4] Find Employee": 
        id = st.text_input("Enter Employee id :", key="employeeid")

        if id:
            find(smt, fin, id)
                
            

# delete --------------------------------------------------------------------------------------------------------------------------
    elif work=="5] Delete Employee":
     delete(smt,dele)





 else:
    st.markdown(
    "<h2 style='color:red;'>Please connect to database</h2>",
    unsafe_allow_html=True
   )
    if st.button("connect to database"):
        st.rerun()

except Exception as e:
    st.error(e)














