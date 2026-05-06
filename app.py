from flask import Flask, render_template, request, redirect, url_for
import datetime
import os

app = Flask(__name__)

# Ensure applications folder exists
os.makedirs("applications", exist_ok=True)

# FIX: This allows the {{ now.year }} in base.html to work
@app.context_processor
def inject_now():
    return {'now': datetime.datetime.utcnow()}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    # Make sure you created services.html in the /templates folder!
    return render_template('services.html')

@app.route('/careers', methods=['GET', 'POST'])
def careers():
    if request.method == 'POST':
        data = request.form.to_dict()
        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"applications/app_{timestamp}.txt"
        
        with open(filename, 'w') as f:
            for key, value in data.items():
                f.write(f"{key}: {value}\n")
        
        return redirect(url_for('thank_you'))
    
    return render_template('careers.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/thank-you')
def thank_you():
    return render_template('thank_you.html')

if __name__ == '__main__':
    app.run(debug=True)