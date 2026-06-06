import streamlit as st
import time as t


def load(a,z):
    status=st.empty()
    bar=st.progress(0)
    for i in range(100):
        status.text(f"{a} {i+1}%")
        bar.progress(i+1)
        t.sleep(0.01)
    st.success(z)
    t.sleep(1)
    

@st.dialog("Inserting record")
def insul(a,z):
    
        load(a,z)
        if st.button("ok"): 
            st.session_state.eids=""
            st.session_state.enam=""
            st.session_state.esalary=""
            st.session_state.enom=""
            st.rerun()
        

def home(con):
    st.toast("Welcome! 🎉")
    st.success("database connected successfully")
    st.title("Employee Management System")
    st.image("ems2.png", width=800)
    st.write("Welcome to Employee Management System.")
    st.write("Please select an option from the sidebar to manage employee records.")
    
    st.warning("Please connect to database if any error occurs.")
    
    if st.button("Please connect to database"):
        con()


def ins(smt):
    st.subheader("Insert Employee Record")
    try:
        eid=st.text_input("enter employee id",key="eids")
        en=st.text_input("enter employee name",key="enam")
        eg=st.selectbox("gender",["male","female","others"],key="gender")
        dob=st.date_input("enter employee date of birth",key="dob")
        ec=st.selectbox("enter employee city",["delhi","mumbai","kolkata","chennai"],key="enter employee city")
        es=st.text_input("enter employee salary",key="esalary")
        em=st.text_input("enter employee no.",key="enom")

        
        if st.button("Submit"):
            try:
                
                s=f"insert into new_table values ( {eid} , '{en}', '{dob}' , '{eg}' , '{ec}' , '{es}' , '{em}' ) "
                db = st.session_state.data
                smt=db.cursor()
                smt.execute(s)
                db.commit()
                a="inserting employee record"
                z="Employee record inserted successfully...."
                insul(a,z)
                                            
            except Exception as e:
                st.error(e)
    except Exception as e:
                st.error(e)


def dis(smt):
     st.subheader("Display Employee Records")
     try:
            smt.execute("select * from new_table")
            records=smt.fetchall()
            st.dataframe(records)
     except Exception as e:
            st.error(e)


def update(smt,up):
     st.subheader("Update Employee Record")
     try:
        id=st.text_input("Enter Employee id : ")
        
        if id!='':
            smt.execute(f'Select * from new_table where id={id}')
    
            record=smt.fetchone()
            if (record):
                em=st.text_input('Employee Name',value=f"{record['name']}")
                dob=st.text_input('Employee Date of Birth',value=f"{record['dob']}")
                eg=st.selectbox('Employee Gender',["male","female","others"],placeholder=f"{record['gender']}")
                ec=st.selectbox('Employee City',options=["delhi","mumbai","kolkata","chennai"],placeholder=f"{record['city']}")
                es=st.text_input('Employee Salary',value=f"{record['salary']}")
                en=st.text_input('Employee Phone Number',value=f"{record['mobileno.']}")

                if st.button("Update"):
                    a="Record updating "
                    z='Employee updated successfully....'
                    up(em,dob,eg,ec,es,en,id,a,z)
            
                
            else:
                st.error(f'Employee not exist {id}')

 

     except Exception as e:
        st.error(e)


def find(smt,fin, id):
     st.subheader("Find employee record")
     try:        
        if id!='':
            smt.execute(f'Select * from new_table where id={id}')
    
            record=smt.fetchone()
            
            if(record):
                a="Finding record "
                z="record found"
                load(a,z)
                fin(record)
            else:
                st.error(f'Employee not exist {id}')
        

     except Exception as e:
        st.error(e)
    

def delete(smt,dele):
     st.subheader("Delete Employee Record")
     try:
         id=st.text_input("Enter Employee ID u want to delete :  ")
         if id!='':
        
          smt.execute(f'Select * from new_table where id={id}')
    
          record=smt.fetchone()
          if (record):
            st.write("Employee id :",record['id'])

            st.write(" Employee Name :",record['name'])

            st.write(" Employee date of birth :",record['dob'])

            st.write(" Employee gender :",record['gender'])

            st.write(" Employee city :",record['city'])

            st.write(" Employee salary :",record['salary'])

            st.write(" Employee phone number :",record['mobileno.'])
        
            ch=st.radio('Do you want to delete above record yes/no:', ['yes', 'no'])

            if(ch.lower()=='yes'):
             if st.button("Delete"):
                a="Deleting record "
                z="Employee deleted successfully...."
                dele(id,a,z)
                
            elif(ch.lower()=='no'):
                st.info('Deletion cancelled.')
          else:
            st.error(f'Employee not exist {id}')
    
 

     except Exception as e:
            st.error(e)