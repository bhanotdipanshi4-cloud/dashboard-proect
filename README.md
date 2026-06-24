# 🎮 Gaming & Academic Performance Dashboard

A comprehensive Streamlit dashboard analyzing the relationship between gaming habits and academic performance.

## Features

- **Interactive Visualizations**: Scatter plots, histograms, box plots, and correlation matrices
- **Real-time Filtering**: Filter by gender, gaming genre, and stress level
- **Key Metrics**: Display average grades, gaming hours, study hours, and addiction scores
- **Genre Analysis**: Analyze performance across different gaming genres
- **Data Export**: Download filtered data as CSV
- **Responsive Design**: Works on desktop, tablet, and mobile devices

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/gaming-academic-dashboard.git
   cd gaming-academic-dashboard
   ```

2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the dashboard**
   ```bash
   streamlit run app.py
   ```

   The dashboard will open in your browser at `http://localhost:8501`

## Deployment Options

### Option 1: Deploy to Streamlit Cloud (Recommended - Free!)

1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Deploy to Streamlit Cloud**
   - Go to [Streamlit Cloud](https://share.streamlit.io/)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository, branch, and main file (`app.py`)
   - Click "Deploy"

3. **Share your live dashboard URL**
   - Your app will be live at: `https://YOUR_USERNAME-gaming-academic-dashboard.streamlit.app`

### Option 2: Deploy to Heroku

1. **Create a `Procfile` in root directory**
   ```
   web: streamlit run app.py
   ```

2. **Create a `setup.sh` in root directory**
   ```bash
   mkdir -p ~/.streamlit/
   echo "[server]
   headless = true
   port = \$PORT
   enableCORS = false
   " > ~/.streamlit/config.toml
   ```

3. **Deploy**
   ```bash
   heroku create your-app-name
   git push heroku main
   heroku open
   ```

### Option 3: Deploy to AWS/Azure

See [Streamlit Documentation](https://docs.streamlit.io/knowledge-base/deploy) for detailed instructions.

## Project Structure

```
.
├── app.py                             # Main Streamlit app
├── Gaming_Academic_Performance.csv    # Dataset
├── requirements.txt                   # Python dependencies
├── README.md                          # This file
├── .gitignore                         # Git ignore file
└── .streamlit/
    └── config.toml                    # Streamlit configuration
```

## Data

The dashboard uses the `Gaming_Academic_Performance.csv` dataset containing:
- Student demographics (gender, stress level)
- Academic metrics (grades, study hours, sleep hours)
- Gaming habits (gaming hours, gaming genre, device usage)
- Health metrics (addiction score, reaction time)

## Technologies Used

- **Streamlit**: Web app framework for Python
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive visualizations
- **NumPy**: Numerical computing

## Usage Tips

1. Use the sidebar filters to focus on specific student groups
2. Hover over chart elements to see detailed information
3. Click legend items to toggle data series on/off
4. Download filtered data for further analysis

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Troubleshooting

### App won't run locally
- Make sure Python 3.8+ is installed: `python --version`
- Verify all dependencies are installed: `pip list`
- Try upgrading Streamlit: `pip install --upgrade streamlit`

### CSV file not found
- Ensure `Gaming_Academic_Performance.csv` is in the same directory as `app.py`
- Check file name spelling and capitalization

### Charts not displaying
- Clear Streamlit cache: Delete `.streamlit` folder and rerun
- Try a different browser (Chrome, Firefox, Edge)

## Contact & Support

- 📧 Email: your.email@example.com
- 🐛 Issues: Open an issue on GitHub
- 📚 Docs: [Streamlit Documentation](https://docs.streamlit.io/)
- 
