import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# Set page config
st.set_page_config(page_title="Gaming & Academic Performance", layout="wide")

# Load data
@st.cache_data
def load_data():
    return pd.read_csv('Gaming_Academic_Performance.csv')

df = load_data()

# Title
st.title("🎮 Gaming & Academic Performance Dashboard")

# KPIs
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric("Total Students", len(df))
with col2:
    st.metric("Avg Grades", f"{df['grades'].mean():.1f}")
with col3:
    st.metric("Avg Gaming Hours", f"{df['gaming_hours'].mean():.1f}h")
with col4:
    st.metric("Avg Addiction Score", f"{df['addiction_score'].mean():.1f}")
with col5:
    st.metric("Avg Study Hours", f"{df['study_hours'].mean():.1f}h")

# Row 1: Key Relationships
col1, col2 = st.columns(2)

with col1:
    fig1 = px.scatter(df, x='gaming_hours', y='grades', 
                      color='stress_level', size='device_usage',
                      hover_data=['study_hours', 'sleep_hours', 'addiction_score'],
                      title='Gaming Hours vs Grades (by Stress Level)',
                      labels={'gaming_hours': 'Gaming Hours', 'grades': 'Grade Score'})
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.scatter(df, x='study_hours', y='grades',
                      color='stress_level', size='reaction_time_ms',
                      hover_data=['gaming_hours', 'addiction_score'],
                      title='Study Hours vs Grades (by Stress Level)',
                      labels={'study_hours': 'Study Hours', 'grades': 'Grade Score'})
    st.plotly_chart(fig2, use_container_width=True)

# Row 2: Distributions
col1, col2, col3 = st.columns(3)

with col1:
    fig3 = px.histogram(df, x='stress_level', title='Stress Level Distribution',
                        color='stress_level')
    st.plotly_chart(fig3, use_container_width=True)

with col2:
    fig4 = px.pie(df, names='gaming_genre', title='Gaming Genre Distribution')
    st.plotly_chart(fig4, use_container_width=True)

with col3:
    fig5 = px.bar(df.groupby('gender').agg({'grades': 'mean'}).reset_index(),
                  x='gender', y='grades', title='Avg Grades by Gender',
                  color='gender')
    st.plotly_chart(fig5, use_container_width=True)

# Row 3: Detailed Analysis
st.subheader("📊 Detailed Analysis by Stress Level")
col1, col2 = st.columns(2)

with col1:
    stress_stats = df.groupby('stress_level').agg({
        'grades': ['mean', 'std'],
        'gaming_hours': 'mean',
        'study_hours': 'mean',
        'sleep_hours': 'mean',
        'addiction_score': 'mean',
        'attendance': 'mean'
    }).round(2)
    st.dataframe(stress_stats, use_container_width=True)

with col2:
    fig6 = px.box(df, x='stress_level', y='grades', color='stress_level',
                  title='Grade Distribution by Stress Level')
    st.plotly_chart(fig6, use_container_width=True)

# Row 4: Correlation heatmap
st.subheader("🔥 Correlation Analysis")
numeric_cols = df.select_dtypes(include=[np.number]).columns
corr_matrix = df[numeric_cols].corr()
fig7 = px.imshow(corr_matrix, title='Feature Correlation Heatmap',
                 color_continuous_scale='RdBu', zmin=-1, zmax=1)
st.plotly_chart(fig7, use_container_width=True)

# Row 5: Additional insights
st.subheader("💡 Key Insights")
col1, col2, col3 = st.columns(3)

with col1:
    high_stress = df[df['stress_level'] == 'High']['grades'].mean()
    low_stress = df[df['stress_level'] == 'Low']['grades'].mean()
    st.info(f"**Stress Impact**: High stress avg grade: {high_stress:.1f}, Low stress: {low_stress:.1f}")

with col2:
    high_gaming = df[df['gaming_hours'] > df['gaming_hours'].median()]['grades'].mean()
    low_gaming = df[df['gaming_hours'] <= df['gaming_hours'].median()]['grades'].mean()
    st.info(f"**Gaming Impact**: High gamers avg: {high_gaming:.1f}, Low gamers: {low_gaming:.1f}")

with col3:
    corr_game_grade = df['gaming_hours'].corr(df['grades'])
    corr_study_grade = df['study_hours'].corr(df['grades'])
    st.info(f"**Correlations**: Gaming-Grade: {corr_game_grade:.2f}, Study-Grade: {corr_study_grade:.2f}")

# Data Table
st.subheader("📋 Full Dataset")
st.dataframe(df, use_container_width=True)
