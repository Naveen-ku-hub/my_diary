from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# This list will hold our diary entries while the app is running
diary_entries = []

# 1. The Home Page (Shows all entries)
@app.route('/')
def index():
    return render_template('index.html', entries=diary_entries)

# 2. The "Add" Page (The form to write a new entry)
@app.route('/add', methods=['GET', 'POST'])
def add_entry():
    if request.method == 'POST':
        # When you click "Save", Flask grabs what you typed
        title = request.form.get('title')
        content = request.form.get('content')
        date = datetime.now().strftime("%B %d, %Y")
        
        # We put your text into a little "package" (dictionary)
        diary_entries.append({"title": title, "content": content, "date": date})
        
        # Go back to the home page
        return redirect(url_for('index'))
    
    # If you just clicked the link, just show the form page
    return render_template('add.html')

if __name__ == '__main__':
    app.run(debug=True)