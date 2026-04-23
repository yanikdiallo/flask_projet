from flask import Flask, render_template, request
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns




app  = Flask (__name__)



@app.route('/')
def welcome():
    return render_template('welcome.html')


@app.route('/index')
def index():
    return render_template('index.html')



@app.route('/about')
def about():
    return render_template('about.html')




@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        
       
        # Here you can process the form data as needed
        return f'Thank you, {name}! Your message has been received.'
    
    
    return render_template('form.html')


@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        name = request.form['name']
        
        return f'Thank you, {name}! Your message has been received.'
    
    
    return render_template('form.html')



if __name__ == '__main__':
    app.run(debug=True)