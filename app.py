import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title("Student Performance Data Analysis")

# Load Dataset
df = pd.read_csv("StudentsPerformance.csv")

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Dataset Information")
st.write("Shape of dataset:", df.shape)

st.subheader("Basic Statistics")
st.dataframe(df.describe())

# Rename Columns
df.columns = ['gender', 'race', 'parent_education', 'lunch',
              'test_prep', 'math_score', 'reading_score', 'writing_score']

st.subheader("Average Scores")
st.write(df[['math_score', 'reading_score', 'writing_score']].mean())

st.subheader("Maximum Scores")
st.write(df[['math_score', 'reading_score', 'writing_score']].max())

st.subheader("Minimum Scores")
st.write(df[['math_score', 'reading_score', 'writing_score']].min())

st.subheader("Average Scores by Gender")
st.dataframe(df.groupby('gender')[['math_score', 'reading_score', 'writing_score']].mean())

st.subheader("Average Scores by Test Preparation")
st.dataframe(df.groupby('test_prep')[['math_score', 'reading_score', 'writing_score']].mean())

st.subheader("Correlation Between Scores")
st.dataframe(df[['math_score', 'reading_score', 'writing_score']].corr())

# Visualization 1
st.subheader("Bar Chart: Average Scores by Gender")
fig1 = df.groupby('gender')[['math_score','reading_score','writing_score']].mean().plot(kind='bar')
plt.title("Average Scores by Gender")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
st.pyplot(plt.gcf())
plt.clf()

# Visualization 2
st.subheader("Line Chart: Math Score Distribution")
plt.plot(df['math_score'])
plt.title("Math Score Distribution")
plt.ylabel("Math Score")
st.pyplot(plt.gcf())
plt.clf()

# Visualization 3
st.subheader("Pie Chart: Test Preparation Distribution")
df['test_prep'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Test Preparation Distribution")
plt.ylabel("")
st.pyplot(plt.gcf())
plt.clf()

st.subheader("Final Insights")
st.write("""
- Female students perform better in reading and writing.
- Male students slightly perform better in math.
- Students who completed test preparation scored higher.
- Reading and writing scores are strongly related.
- Most students did not complete the test preparation course.
""")