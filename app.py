from flask import Flask, render_template, jsonify, request
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import json
import base64
import os

app = Flask(__name__)

# Load cleaned data
DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cleaned_data.csv')
try:
    df = pd.read_csv(DATA_PATH)
except Exception as e:
    print(f"Failed to load data: {e}")
    df = pd.DataFrame()

# Train and save model
model = None
scaler = None

def train_model():
    global model, scaler
    try:
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        if 'Quantity' in numeric_cols:
            numeric_cols.remove('Quantity')
        
        X = df[numeric_cols].copy()
        y = df['Quantity']
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        
        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X_train_scaled, y_train)
    except Exception as e:
        print(f"Model training error: {e}")

# Train model on startup
if not df.empty:
    train_model()


def _decode_bdata(obj):
    """Convert Plotly binary-encoded arrays to plain lists for the browser."""
    if isinstance(obj, dict):
        if 'bdata' in obj and 'dtype' in obj:
            raw = base64.b64decode(obj['bdata'])
            arr = np.frombuffer(raw, dtype=np.dtype(obj['dtype']))
            return arr.tolist()
        return {k: _decode_bdata(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_decode_bdata(item) for item in obj]
    return obj


def plotly_json_response(fig):
    """Return chart JSON with plain arrays (no binary blobs)."""
    fig.update_layout(autosize=True)
    payload = _decode_bdata(json.loads(fig.to_json()))
    return jsonify(payload)


@app.route('/')
def dashboard():
    return render_template('index.html')

@app.route('/api/data-summary')
def data_summary():
    return jsonify({
        'total_rows': len(df),
        'total_columns': len(df.columns),
        'columns': df.columns.tolist(),
        'dtypes': df.dtypes.astype(str).to_dict()
    })

@app.route('/api/statistics')
def statistics():
    stats = {
        'numerical': df.describe().to_dict(),
        'categorical': {}
    }
    
    for col in df.select_dtypes(include=['object']).columns:
        stats['categorical'][col] = df[col].value_counts().head(10).to_dict()
    
    return jsonify(stats)

@app.route('/api/charts/distribution')
def distribution_chart():
    try:
        numerical_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=[f'Distribution of {col}' for col in numerical_cols[:4]]
        )
        
        for idx, col in enumerate(numerical_cols[:4], 1):
            row = (idx - 1) // 2 + 1
            col_pos = (idx - 1) % 2 + 1
            fig.add_trace(
                go.Histogram(
                    x=df[col].tolist(),
                    name=col,
                    nbinsx=30,
                    marker_color='#00d4ff'
                ),
                row=row, col=col_pos
            )
        
        fig.update_layout(
            height=600,
            showlegend=False,
            title_text="Data Distributions",
            template="plotly_dark",
            paper_bgcolor='#151b28',
            plot_bgcolor='#0f1419',
            font=dict(color='#e0e0e0', family='Segoe UI'),
            title_font_size=20
        )
        
        return plotly_json_response(fig)
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/charts/correlation')
def correlation_chart():
    try:
        numerical_df = df.select_dtypes(include=[np.number])
        corr_matrix = numerical_df.corr()
        
        corr_values = corr_matrix.values.tolist()
        fig = go.Figure(data=go.Heatmap(
            z=corr_values,
            x=corr_matrix.columns.tolist(),
            y=corr_matrix.columns.tolist(),
            colorscale='RdBu',
            zmid=0,
            text=np.round(corr_matrix.values, 2).tolist(),
            texttemplate='%{text}',
            textfont={"size": 10},
            colorbar=dict(title="Correlation")
        ))
        fig.update_layout(
            title='Correlation Matrix',
            height=500,
            xaxis={'side': 'bottom'},
            template="plotly_dark",
            paper_bgcolor='#151b28',
            plot_bgcolor='#0f1419',
            font=dict(color='#e0e0e0', family='Segoe UI'),
            title_font_size=18
        )
        return plotly_json_response(fig)
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/charts/boxplot')
def boxplot_chart():
    try:
        numerical_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        fig = go.Figure()
        for col in numerical_cols[:4]:
            fig.add_trace(go.Box(
                y=df[col].tolist(),
                name=col,
                marker_color='#00d4ff'
            ))
        
        fig.update_layout(
            title='Box Plots',
            height=500,
            template="plotly_dark",
            paper_bgcolor='#151b28',
            plot_bgcolor='#0f1419',
            font=dict(color='#e0e0e0', family='Segoe UI'),
            title_font_size=18
        )
        return plotly_json_response(fig)
    except Exception as e:
        return jsonify({'error': str(e)})


@app.route('/api/charts/model')
def model_chart():
    """Model-related chart: feature importance and actual vs predicted."""
    try:
        if model is None or scaler is None or df.empty:
            return jsonify({'error': 'Model not trained yet'})

        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        if 'Quantity' in numeric_cols:
            numeric_cols.remove('Quantity')

        X = df[numeric_cols].copy()
        y = df['Quantity']
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        y_pred = model.predict(scaler.transform(X_test))

        importances = model.feature_importances_.tolist()
        features = numeric_cols

        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=['Feature Importance (Random Forest)', 'Actual vs Predicted Quantity'],
            horizontal_spacing=0.12
        )

        fig.add_trace(
            go.Bar(
                x=importances,
                y=features,
                orientation='h',
                marker_color='#00d4ff',
                name='Importance'
            ),
            row=1, col=1
        )

        fig.add_trace(
            go.Scatter(
                x=y_test.tolist(),
                y=y_pred.tolist(),
                mode='markers',
                marker=dict(color='#00d4ff', size=8, opacity=0.7),
                name='Predictions'
            ),
            row=1, col=2
        )

        max_val = max(float(y_test.max()), float(max(y_pred)))
        fig.add_trace(
            go.Scatter(
                x=[0, max_val],
                y=[0, max_val],
                mode='lines',
                line=dict(color='#e74c3c', dash='dash'),
                name='Perfect fit',
                showlegend=True
            ),
            row=1, col=2
        )

        fig.update_xaxes(title_text='Importance', row=1, col=1)
        fig.update_yaxes(title_text='Feature', row=1, col=1)
        fig.update_xaxes(title_text='Actual Quantity', row=1, col=2)
        fig.update_yaxes(title_text='Predicted Quantity', row=1, col=2)

        fig.update_layout(
            height=500,
            title_text='Model Performance',
            template='plotly_dark',
            paper_bgcolor='#151b28',
            plot_bgcolor='#0f1419',
            font=dict(color='#e0e0e0', family='Segoe UI'),
            title_font_size=18,
            showlegend=True
        )

        return plotly_json_response(fig)
    except Exception as e:
        return jsonify({'error': str(e)})


@app.route('/api/predict', methods=['POST'])
def predict():
    """Make prediction using the trained model"""
    try:
        data = request.json
        
        # Get feature columns (numeric, excluding Quantity)
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        if 'Quantity' in numeric_cols:
            numeric_cols.remove('Quantity')
        
        # Extract features from request
        features = [data.get(col, df[col].mean()) for col in numeric_cols]
        features = np.array(features).reshape(1, -1)
        
        # Scale and predict
        features_scaled = scaler.transform(features)
        prediction = model.predict(features_scaled)[0]
        
        return jsonify({
            'prediction': round(float(prediction), 2),
            'features_used': numeric_cols,
            'status': 'success'
        })
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'})

@app.route('/api/model-info')
def model_info():
    """Get model information and feature importance"""
    try:
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        if 'Quantity' in numeric_cols:
            numeric_cols.remove('Quantity')
        
        feature_importance = dict(zip(numeric_cols, model.feature_importances_))
        feature_importance = dict(sorted(feature_importance.items(), key=lambda x: x[1], reverse=True))
        
        return jsonify({
            'model_type': 'Random Forest Regressor',
            'features': numeric_cols,
            'feature_importance': feature_importance,
            'status': 'success'
        })
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
