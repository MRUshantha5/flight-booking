
from flask import Flask, render_template, request
import os

app = Flask(__name__, static_folder='static', static_url_path='/static')

@app.route('/')
def home():
        return render_template('home.html')

@app.route('/book', methods = ["GET","POST"])
def book():
    if request.method == 'POST':
         name = request.form['name']
         flight = request.form['flight']
         date = request.form['date']

         return render_template('success.html', name=name, flight=flight, date=date)         
         
    return render_template('book.html')       
              
        
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
