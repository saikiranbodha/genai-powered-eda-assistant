import streamlit as st
import pandas as pd

st.title(" GenAI-Powered EDA Assistant ")

uploaded_file = st.file_uploader("Upload your dataset (CSV)", type=["csv"])

if uploaded_file:
    try:
        df = pd.read_csv(uploaded_file)
        st.success(" File uploaded successfully!")
        st.dataframe(df.head())

        user_input = st.text_input("Ask a question about your dataset:")

        if user_input:
            st.subheader("Answer :")

            if "top 3 columns with highest average" in user_input.lower():
                numeric_cols = df.select_dtypes(include='number')
                if not numeric_cols.empty:
                    averages = numeric_cols.mean().sort_values(ascending=False).head(3)
                    averages_df = pd.DataFrame({
                        "Column Name": averages.index,
                        "Average Value": averages.values
                    })
                    st.table(averages_df)

                else:
                    st.write("No numeric columns found in dataset.")

            elif "summary" in user_input.lower():
                st.write("Dataset Summary:")
                st.dataframe(df.describe())

            elif "columns" in user_input.lower():
                st.write("Column Names in Dataset:")
                st.write(df.columns.tolist())

            elif "head" in user_input.lower():
                st.write("First 5 rows of dataset:")
                st.dataframe(df.head())

            else:
                st.write(" I cannot fully answer this question locally. "
                         "Once you have OpenAI API access, the AI will provide detailed insights.")

    except Exception as e:
        st.error(f" Error reading file: {e}")

else:
    st.info("Please upload a CSV file to get started.")
