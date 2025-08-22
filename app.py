from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def base():
    return render_template('base.html')  

@app.route('/home')
def home():
    return render_template('home.html')  

@app.route('/therapy')
def therapy():
    return render_template('therapy.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/meditation')
def meditation():
    return render_template('meditation.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/trial')
def trial():
    return render_template('trial.html') 

@app.route('/family-therapy')
def family_therapy():
    return render_template('family_therapy.html')   

@app.route('/form')
def form():
    return render_template('form.html') 

@app.route('/payment')
def payment():
    return render_template('payment.html')  

if __name__ == '__main__':
    app.run(debug=True)