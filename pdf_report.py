from fpdf import FPDF
import streamlit as st
import email_alert
def create_pdf(name,attendance,marks,prediction):
    pdf=FPDF()
    pdf.add_page()
    pdf.set_font("Arial","B",18)
    pdf.cell(200,16,"Student Performance Report",ln=True,align="C")
    pdf.ln(10)
    pdf.set_font("Arial",size=12)
    pdf.cell(200,10,f"Student Name:{name}",ln=True)
    pdf.cell(200,10,f"Student Attendance:{attendance}",ln=True)
    pdf.cell(200,10,f"Student Marks:{marks}",ln=True)
    pdf.cell(200,10,f"Student Prediction:{prediction}",ln=True)
    pdf.ln(10)
    if attendance < 75:
        suggestion="Improve attendance to increase performance"
    else:
        suggestion="Keep it up!!Good Job."
    pdf.multi_cell(0,10,f"Suggestion:{suggestion}")
    pdf.output("Student_report.pdf")
    with open ("Student_report.pdf","rb") as file:
        st.download_button("Download your Pdf Report",data=file,file_name="Student_report.pdf",
                              mime="application/pdf")
def app():
 st.title("Students Performance Predictor")
 name=st.text_input("Enter Student Name:")
 attendance=st.number_input("Enter Attendance :")
 marks=st.number_input("Enter Current Marks:")
 student_email=st.text_input("Enter student email")
 prediction = marks+5
 if prediction>100:
    prediction=100
 if st.button("Generate Button"):
    st.success(f"Predicted Score:{prediction}")
    create_pdf(name,attendance,marks,prediction)
    if attendance<60 or prediction<45:
        email_alert.send_email(student_email,name,attendance,prediction)
        st.success("Alert Email Sent ")
    else:
       st.error("No email required")





        
