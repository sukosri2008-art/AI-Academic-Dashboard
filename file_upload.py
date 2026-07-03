import streamlit as st
import pandas as pd
import  matplotlib.pyplot as plt
def app():
    uploaded_file = st.file_uploader("Upload CSV",type=["csv"])
    if uploaded_file is not None:
        df=pd.read_csv(uploaded_file)
        st.success("File Uploaded!")
        st.dataframe(df.head())
        st.session_state["df"]=df
        st.write("Rows:",df.shape[0])
        st.write("Columns:",df.shape[1])
        st.write(df.isnull().sum)
        numeric_cols=df.select_dtypes(include=['int64','float64']).columns
        if len(numeric_cols)>0:
            selected_col = st.selectbox("Select Column",numeric_cols, key="hist_column")
            fig,ax=plt.subplots()
            ax.hist(df[numeric_cols],bins=20)
            st.pyplot(fig)
        if len(numeric_cols)>1:
            selected_col = st.selectbox("Select Column",numeric_cols, key="corr_column")
            fig,ax=plt.subplots()
            cax=ax.matshow(df[numeric_cols].corr())
            fig.colorbar(cax)
            st.pyplot(fig)
        csv=df.to_csv(index=False).encode('utf-8')
        st.download_button("Download CSV",csv,"data_project.csv","text/csv")




        
        
        
