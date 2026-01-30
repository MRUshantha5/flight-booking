
from flask import Flask, render_template, request 

app = Flask(__name__)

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
    app.run(debug=True)
