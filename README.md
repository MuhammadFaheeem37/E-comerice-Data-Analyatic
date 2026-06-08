# Data Analytics Dashboard Project

A comprehensive data analysis and visualization dashboard built with Python, Flask, HTML, CSS, and JavaScript.

## 📋 Project Structure

```
interneship project/
├── Dataset for Data Analytics.xlsx    # Original dataset
├── cleaned_data.csv                   # Preprocessed dataset
├── data_visualizations.png            # Generated visualizations
├── model_info.txt                     # Model performance metrics
├── requirements.txt                   # Python dependencies
├── data_analysis.py                   # Data preprocessing and modeling script
├── app.py                             # Flask application
├── templates/
│   └── index.html                     # Dashboard HTML template
├── static/
│   ├── styles.css                     # Dashboard styling
│   └── script.js                      # Dashboard interactivity
└── README.md                          # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation

1. **Navigate to project directory:**
   ```bash
   cd "e:\interneship project"
   ```

2. **Create virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Project

#### Step 1: Run Data Analysis (One-time setup)
```bash
python data_analysis.py
```

This script will:
- Load and explore your dataset
- Clean the data (remove duplicates, handle missing values, remove outliers)
- Generate visualizations
- Train a machine learning model
- Create output files:
  - `cleaned_data.csv` - Cleaned dataset
  - `data_visualizations.png` - Static visualizations
  - `model_info.txt` - Model performance metrics

#### Step 2: Start the Dashboard Server
```bash
python app.py
```

The dashboard will be available at: **http://localhost:5000**

## 📊 Features

### Data Analysis
- **Data Cleaning**: Removes duplicates, handles missing values, removes outliers
- **Exploratory Data Analysis**: Statistical summaries and distributions
- **Machine Learning**: Random Forest model for classification tasks

### Dashboard Features
- 📈 **Interactive Visualizations**
  - Distribution plots
  - Correlation heatmap
  - Box plots
  - Statistical summaries
- 📱 **Responsive Design**: Works on desktop, tablet, and mobile
- 🎨 **Modern UI**: Clean and professional interface
- ⚡ **Real-time Data**: Fetch data from API endpoints

### API Endpoints
- `GET /` - Dashboard home page
- `GET /api/data-summary` - Get dataset summary
- `GET /api/statistics` - Get statistical data
- `GET /api/charts/distribution` - Distribution chart data
- `GET /api/charts/correlation` - Correlation matrix
- `GET /api/charts/boxplot` - Box plot data

## 🛠️ Technologies Used

### Backend
- **Flask** - Web framework
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning
- **Plotly** - Interactive visualizations

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling and animations
- **JavaScript (Vanilla)** - Interactivity
- **Plotly.js** - Interactive charts

## 📝 Customization

### Modify Data Analysis
Edit `data_analysis.py` to:
- Change data preprocessing methods
- Adjust model parameters
- Add new visualizations
- Change target variable for modeling

### Customize Dashboard
- **Colors**: Edit CSS variables in `styles.css`
- **Layout**: Modify HTML structure in `index.html`
- **Charts**: Add new API endpoints in `app.py`
- **Interactivity**: Enhance with JavaScript in `script.js`

## 🐛 Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### Flask server won't start
- Check if port 5000 is already in use
- Change port in `app.py`: `app.run(debug=True, port=5001)`

### Charts not loading
- Ensure `cleaned_data.csv` exists (run `data_analysis.py` first)
- Check browser console for errors (F12)
- Verify API endpoints are responding

### Excel file not found
- Ensure file path in `data_analysis.py` matches your dataset location
- Use absolute paths for file operations

## 📚 Dataset Requirements

Your dataset should be in Excel format (.xlsx) with:
- Numeric columns for quantitative analysis
- Categorical columns for categorical analysis
- No or minimal missing values (handled by the script)

## 🎯 Next Steps

1. Run `python data_analysis.py` to analyze your data
2. Start the Flask server with `python app.py`
3. Open http://localhost:5000 in your browser
4. Explore the interactive dashboard
5. Customize as needed for your specific use case

## 💡 Tips

- For faster data loading, use CSV instead of Excel
- Increase model accuracy by tuning parameters in `data_analysis.py`
- Add more visualizations by creating new routes in `app.py`
- Deploy using platforms like Heroku, AWS, or Azure

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the error messages in the console
3. Verify file paths and data formats
4. Check Flask/API logs for backend issues

---

**Created**: 2024
**Framework**: Flask + Plotly + Vanilla JS
**Status**: Production Ready
