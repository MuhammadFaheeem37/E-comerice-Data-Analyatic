import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import warnings
warnings.filterwarnings('ignore')

# Load dataset
print("Loading dataset...")
file_path = r'E:\interneship project\Dataset for Data Analytics.xlsx'
df = pd.read_excel(file_path)

print("\n=== DATASET OVERVIEW ===")
print(f"Shape: {df.shape}")
print(f"\nFirst few rows:")
print(df.head())
print(f"\nColumn names and types:")
print(df.dtypes)
print(f"\nBasic statistics:")
print(df.describe())

# Check for missing values
print(f"\n=== MISSING VALUES ===")
missing = df.isnull().sum()
print(missing[missing > 0] if missing.sum() > 0 else "No missing values")

# Check for duplicates
print(f"\nDuplicate rows: {df.duplicated().sum()}")

# Data Preprocessing
print("\n=== DATA PREPROCESSING ===")

# Remove duplicates
df_clean = df.drop_duplicates()
print(f"Dataset shape after removing duplicates: {df_clean.shape}")

# Handle missing values
print("Handling missing values...")
for col in df_clean.columns:
    if df_clean[col].isnull().sum() > 0:
        if df_clean[col].dtype in ['float64', 'int64']:
            df_clean[col].fillna(df_clean[col].mean(), inplace=True)
        else:
            df_clean[col].fillna(df_clean[col].mode()[0], inplace=True)

# Remove outliers using IQR method for numerical columns
print("Removing outliers...")
numerical_cols = df_clean.select_dtypes(include=[np.number]).columns
for col in numerical_cols:
    Q1 = df_clean[col].quantile(0.25)
    Q3 = df_clean[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    df_clean = df_clean[(df_clean[col] >= lower_bound) & (df_clean[col] <= upper_bound)]

print(f"Dataset shape after cleaning: {df_clean.shape}")

# Save cleaned dataset
df_clean.to_csv(r'E:\interneship project\cleaned_data.csv', index=False)
print("Cleaned data saved to cleaned_data.csv")

# Create visualizations
print("\n=== CREATING VISUALIZATIONS ===")
plt.style.use('seaborn-v0_8-darkgrid')

# Create a figure with multiple subplots
fig = plt.figure(figsize=(15, 10))

# Distribution plots for numerical columns
numerical_cols_list = list(numerical_cols)
for idx, col in enumerate(numerical_cols_list[:4], 1):
    ax = fig.add_subplot(2, 3, idx)
    df_clean[col].hist(bins=30, ax=ax)
    ax.set_title(f'Distribution of {col}')
    ax.set_xlabel(col)
    ax.set_ylabel('Frequency')

# Correlation heatmap
ax = fig.add_subplot(2, 3, 5)
corr_matrix = df_clean[numerical_cols_list].corr()
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', ax=ax, square=True)
ax.set_title('Correlation Matrix')

plt.tight_layout()
plt.savefig(r'E:\interneship project\data_visualizations.png', dpi=300, bbox_inches='tight')
print("Visualizations saved to data_visualizations.png")
plt.close()

# Model Building (if there's a target column)
print("\n=== BUILDING PREDICTIVE MODEL ===")

# Try to identify a target variable (assuming last numerical column or a column with binary values)
categorical_cols = df_clean.select_dtypes(include=['object']).columns.tolist()

# Check if there's a likely target variable
possible_targets = []
for col in df_clean.columns:
    if df_clean[col].dtype in ['int64', 'float64']:
        unique_vals = df_clean[col].nunique()
        if unique_vals <= 10:
            possible_targets.append(col)

if possible_targets:
    target = possible_targets[0]
    print(f"Using '{target}' as target variable")
    
    # Prepare features - only use numeric columns
    numeric_cols = df_clean.select_dtypes(include=[np.number]).columns.tolist()
    numeric_cols = [col for col in numeric_cols if col != target]  # Remove target
    
    X = df_clean[numeric_cols].copy()
    y = df_clean[target]
    
    print(f"Using {len(numeric_cols)} numeric features for modeling")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test_scaled)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)
    print(f"\nModel R² Score: {r2:.4f}")
    print(f"RMSE: {rmse:.4f}")
    
    # Save model info
    with open(r'E:\interneship project\model_info.txt', 'w') as f:
        f.write(f"Model: Random Forest Regressor\n")
        f.write(f"R² Score: {r2:.4f}\n")
        f.write(f"RMSE: {rmse:.4f}\n")
        f.write(f"MSE: {mse:.4f}\n")
        f.write(f"\nFeature Importance:\n")
        for feat, imp in sorted(zip(numeric_cols, model.feature_importances_), key=lambda x: x[1], reverse=True):
            f.write(f"{feat}: {imp:.4f}\n")
else:
    print("No suitable target variable found. Using first numerical column as target.")

print("\n=== ANALYSIS COMPLETE ===")
print("Output files created:")
print("1. cleaned_data.csv - Cleaned dataset")
print("2. data_visualizations.png - Data visualizations")
print("3. model_info.txt - Model information")
