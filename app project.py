import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
import file_upload
import chatbot_project1
import pdf_report
import voice_assistant
st.set_page_config(page_title="AI College Assistant",
                   page_icon="👩‍🎓) ",  
                   layout="wide")
if "logged_in" not in st.session_state:
    st.session_state.logged_in=False
def login():
     st.title( "👩‍🎓) Student Login")
     username=st.text_input("Username")
     password=st.text_input("Password",type="password")
     if st.button("Login"):
        if username == "Admin" and password == "1234":
            st.session_state.logged_in=True
            st.success("Login Successful")
            st.rerun()
        else:
            st.error("Invalid Username or Password")
if not st.session_state.logged_in:
    login()
    st.stop()
data = pd.read_csv(r"C:\Users\srija\Downloads\enhanced_student_habits_performance_dataset.csv")
df=pd.DataFrame(data)
features=[
    "study_hours_per_day",
    "attendance_percentage",
          "sleep_hours",
    "stress_level",
    "previous_gpa",
          ]
X=df[features]
y=df["exam_score"]
model=LinearRegression()
model.fit(X,y)
st.title("👩‍🎓 STUDENT  PERFORMANCE DASHBOARD")
menu=st.sidebar.radio("Navigation",["Overview","Student Search","Analytics",
                                    "Prediction","Top Students","Risk Analysis","Dataset","File Upload","Chatbot",
                                    "Pdf Report","voice_assisstant_page"])
if menu=="Overview":
    st.header("📊 DATASET OVERVIEW")
    col1,col2,col3,col4=st.columns(4)
    with col1:
        st.metric("Total Students:",
                  len(df)
                  )
    with col2:
        st.metric("Average Attendance:",
                  round(df["attendance_percentage"].mean() , 2)
                  )
    with col3:
       st.metric("Average GPA:",
                  round(df["previous_gpa"].mean() , 2))
    with col4:
        st.metric("Average Exam Score",
                  round(df["exam_score"].mean(),2))
elif menu == "Student Search":
    st.header("🔎 Student Search")
    student_id = st.selectbox("Select Student ID :",df["student_id"])
    student=df[df["student_id"]== student_id].iloc[0]
    st.write("__--STUDENT DETAILS--__")
    st.write("Age:",student["age"])
    st.write("Gender:",student["gender"])
    st.write("Major:",student["major"])
    st.write("Attendance:",student["attendance_percentage"])
    st.write("Part time :",student["part_time_job"])
    st.write("Study hours:",student["study_hours_per_day"])
    st.write("Sleep hours:",student["sleep_hours"])
    st.write("Exam Score:",student["exam_score"])
elif menu=="Analytics":
    st.header("📈 Analytics")
    st.subheader("Attendance Percentage")
    st.bar_chart(df["attendance_percentage"].head(100))
    st.subheader("Exam Scores")
    st.line_chart(df["exam_score"].head(100))
    st.subheader("Study Hours")
    st.area_chart(df["study_hours_per_day"])
elif menu=="Prediction":
    st.header("Exam Score Prediction")
    study_hours=st.slider("Study Hours Per Day:", 0.0 ,12.0 ,5.0)
    attendance=st.slider("Attendance Percentage:",0.0,100.0,80.0)
    sleep_hours=st.slider("Sleep Hours:",0.0,12.0,7.0)
    stress_level=st.slider("Stress Level:",0.0,10.0,5.0)
    previous_gpa=st.slider("Previous GPA:",0.0,4.0,3.0)
    if st.button("Predict"):
        prediction=model.predict([[study_hours,
                       attendance,
                             sleep_hours,
                            stress_level,
                             previous_gpa]])
        st.success(f"Predicted Exam Score:{prediction[0]:.2f}")
        if prediction[0] >= 90:
            st.balloons()
            st.success(" 🥇  Excellent Performance Predicted")
        elif  prediction[0] >= 75:
            st.snow()
            st.info(" 🥈 Good  Performance Predicted")
        elif  prediction[0] >= 50:
            st.warning("  🥉   Average  Performance Predicted")
        else:
            st.error("  🚨  High Academic Risk")
elif menu=="Pdf Report":
    st.header("Your Details")
    pdf_report.app()
elif menu=="Top Students":
    st.header(" 🎖 Top 10 Students")
    top_students = df.sort_values(by="exam_score",ascending=False).head(10)
    st.dataframe(top_students[[
        "student_id",
        "major",
        "attendance_percentage",
        "previous_gpa",
        "exam_score"]],use_container_width=True)
elif menu=="Risk Analysis":
    st.header(" 🚨  Dropout Risk Analysis")
    risk_count=(df["dropout_risk"].value_counts())
    st.bar_chart(risk_count)
elif menu == "Dataset":
    st.header(" 📝 Full Dataset")
    st.dataframe(df.head(300),use_container_width=True)
elif menu == "File Upload":
    st.header(" 📁  File Upload")
    file_upload.app()
elif menu == "Chatbot":
    st.header(" Talk With Chatbot")
    chatbot_project1.app()
elif menu=="voice_assisstant_page":
    st.header("Your Voice Assisstant")
    st.write("Voice Assisstant Loaded")
    voice_assistant.app()
if st.sidebar.button("Logout"):
        st.session_state.logged_in=False
        st.rerun()
    
