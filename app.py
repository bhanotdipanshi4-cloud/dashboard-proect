import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import os

# Set page config
st.set_page_config(
    page_title="Gaming & Academic Performance Dashboard",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(script_dir, "Gaming_Academic_Performance.csv")
    df = pd.read_csv(csv_path)
    return df

df = load_data()

# Title and description
st.title("🎮 Gaming & Academic Performance Dashboard")
st.markdown("Comprehensive analysis of the relationship between gaming habits and academic performance")
st.markdown("---")

# Sidebar filters - safely handle NaN values
st.sidebar.header("📊 Filters")

# Helper function to safely sort values with potential NaN
def safe_sort(values):
    return sorted([x for x in values if pd.notna(x)])

gender_options = safe_sort(df['gender'].unique())
gender_filter = st.sidebar.multiselect(
    "Gender", 
    options=gender_options, 
    default=gender_options
)

gaming_genre_options = safe_sort(df['gaming_genre'].unique())
gaming_genre_filter = st.sidebar.multiselect(
    "Gaming Genre", 
    options=gaming_genre_options, 
    default=gaming_genre_options
)

stress_options = safe_sort(df['stress_level'].unique())
stress_filter = st.sidebar.multiselect(
    "Stress Level", 
    options=stress_options, 
    default=stress_options
)

# Apply filters
filtered_df = df[
    (df['gender'].isin(gender_filter)) & 
    (df['gaming_genre'].isin(gaming_genre_filter)) &
    (df['stress_level'].isin(stress_filter))
]

# Key metrics
st.subheader("📈 Key Metrics")
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric("Total Students", len(filtered_df))
with col2:
    st.metric("Avg Grade", f"{filtered_df['grades'].mean():.2f}")
with col3:
    st.metric("Avg Gaming Hours", f"{filtered_df['gaming_hours'].mean():.2f}h")
with col4:
    st.metric("Avg Study Hours", f"{filtered_df['study_hours'].mean():.2f}h")
with col5:
    st.metric("Avg Addiction Score", f"{filtered_df['addiction_score'].mean():.2f}")

st.markdown("---")

# Row 1: Key Relationships
st.subheader("📊 Analysis")
col1, col2 = st.columns(2)

# Fix: Create columns with positive values for sizing
filtered_df_plot = filtered_df.copy()
filtered_df_plot['addiction_score_abs'] = filtered_df_plot['addiction_score'].abs() + 1  # Add 1 to avoid zero sizes
filtered_df_plot['device_usage_abs'] = filtered_df_plot['device_usage'].abs() + 1

with col1:
    fig1 = px.scatter(
        filtered_df_plot, 
        x='gaming_hours', 
        y='grades',
        color='stress_level',
        size='addiction_score_abs',
        hover_data=['study_hours', 'sleep_hours', 'addiction_score'],
        title='Gaming Hours vs Grades (by Stress Level)',
        labels={'gaming_hours': 'Gaming Hours', 'grades': 'Grade Score'}
    )
    fig1.update_layout(height=400)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.scatter(
        filtered_df_plot,
        x='study_hours',
        y='grades',
        color='stress_level',
        size='gaming_hours',
        hover_data=['addiction_score', 'sleep_hours'],
        title='Study Hours vs Grades (by Stress Level)',
        labels={'study_hours': 'Study Hours', 'grades': 'Grade Score'}
    )
    fig2.update_layout(height=400)
    st.plotly_chart(fig2, use_container_width=True)

# Row 2: Distribution charts
col1, col2 = st.columns(2)

with col1:
    fig3 = px.histogram(
        filtered_df,
        x='grades',
        color='gender',
        nbins=20,
        title='Grade Distribution by Gender',
        labels={'grades': 'Grade Score', 'count': 'Number of Students'}
    )
    fig3.update_layout(height=400)
    st.plotly_chart(fig3, use_container_width=True)

with col2:
    fig4 = px.box(
        filtered_df,
        x='stress_level',
        y='gaming_hours',
        color='gender',
        title='Gaming Hours Distribution by Stress Level and Gender',
        labels={'gaming_hours': 'Gaming Hours (per week)', 'stress_level': 'Stress Level'}
    )
    fig4.update_layout(height=400)
    st.plotly_chart(fig4, use_container_width=True)

# Row 3: Genre analysis
st.markdown("---")
st.subheader("🎯 Gaming Genre Analysis")
col1, col2 = st.columns(2)

with col1:
    genre_stats = filtered_df.groupby('gaming_genre').agg({
        'grades': 'mean',
        'gaming_hours': 'mean',
        'addiction_score': 'mean'
    }).reset_index()
    
    fig5 = px.bar(
        genre_stats,
        x='gaming_genre',
        y='grades',
        title='Average Grades by Gaming Genre',
        labels={'gaming_genre': 'Gaming Genre', 'grades': 'Average Grade'},
        color='grades',
        color_continuous_scale='Viridis'
    )
    fig5.update_layout(height=400)
    st.plotly_chart(fig5, use_container_width=True)

with col2:
    fig6 = px.bar(
        genre_stats,
        x='gaming_genre',
        y=['gaming_hours', 'addiction_score'],
        title='Gaming Hours & Addiction Score by Genre',
        labels={'gaming_genre': 'Gaming Genre'},
        barmode='group'
    )
    fig6.update_layout(height=400)
    st.plotly_chart(fig6, use_container_width=True)

# Row 4: Correlation and detailed data
st.markdown("---")
st.subheader("🔍 Correlation Analysis")
col1, col2 = st.columns([1, 2])

with col1:
    correlation_cols = ['gaming_hours', 'study_hours', 'sleep_hours', 'grades', 'addiction_score']
    corr_matrix = filtered_df[correlation_cols].corr()
    
    fig7 = px.imshow(
        corr_matrix,
        labels=dict(x="Variable", y="Variable", color="Correlation"),
        title="Correlation Matrix",
        color_continuous_scale='RdBu',
        aspect='auto'
    )
    fig7.update_layout(height=400, width=500)
    st.plotly_chart(fig7, use_container_width=True)

with col2:
    st.write("**Filtered Data Summary:**")
    st.dataframe(filtered_df.describe(), use_container_width=True)

# Row 5: Download section
st.markdown("---")
st.subheader("📥 Download Data")

csv = filtered_df.to_csv(index=False)
st.download_button(
    label="Download Filtered Data as CSV",
    data=csv,
    file_name="gaming_academic_data.csv",
    mime="text/csv"
)
