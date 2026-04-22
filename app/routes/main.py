from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, jsonify
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
import os
import pandas as pd
from app.models import ScanHistory
from app import db
from app.services.ml_service import ml_service

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return redirect(url_for('auth.login'))

@main_bp.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@main_bp.route('/api/history')
@login_required
def api_history():
    history = ScanHistory.query.filter_by(user_id=current_user.id).order_by(ScanHistory.timestamp.desc()).limit(10).all()
    return jsonify([h.to_dict() for h in history])

@main_bp.route('/predict', methods=['GET', 'POST'])
@login_required
def predict():
    results = []
    if request.method == 'POST':
        input_text = request.form.get('messages', '')
        messages = [msg.strip() for msg in input_text.split('\n') if msg.strip()]
        
        for msg in messages:
            label, confidence = ml_service.predict_text(msg)
            
            # Save to history
            history = ScanHistory(
                text=msg,
                label=label,
                confidence=confidence,
                user_id=current_user.id
            )
            db.session.add(history)
            
            results.append({
                'text': msg,
                'label': label,
                'confidence': confidence
            })
        db.session.commit()
    
    return render_template('predict.html', results=results)

@main_bp.route('/batch', methods=['GET', 'POST'])
@login_required
def batch():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file part', 'danger')
            return redirect(request.url)
            
        file = request.files['file']
        if file.filename == '':
            flash('No selected file', 'danger')
            return redirect(request.url)
            
        if file and file.filename.endswith('.csv'):
            filename = secure_filename(file.filename)
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            try:
                df = pd.read_csv(filepath)
                if 'message' not in df.columns:
                    flash("CSV must have 'message' column", "danger")
                    return redirect(url_for('main.batch'))
                    
                result_df = ml_service.predict_batch(df)
                
                # Save batch to history
                for _, row in result_df.iterrows():
                    history = ScanHistory(
                        text=row['text'],
                        label=row['label'],
                        confidence=row['confidence'],
                        user_id=current_user.id
                    )
                    db.session.add(history)
                db.session.commit()

                output_path = os.path.join(current_app.config['UPLOAD_FOLDER'], 'RESULTS_' + filename)
                result_df.to_csv(output_path, index=False)
                
                # Convert to list of dicts for template
                results = result_df.to_dict('records')
                return render_template('predict.html', results=results, from_batch=True, download_file=output_path)
            except Exception as e:
                flash(f"Error processing CSV: {str(e)}", "danger")
                return redirect(url_for('main.batch'))
    
    return render_template('batch.html')
