from flask import Flask, render_template, request
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns




app  = Flask (__name__)



@app.route('/')
def welcome():
    return "Hello, World! site  best course in Flask "


@app.route('/index')
def index():
    return " PAGE iNDEX "


if __name__ == '__main__':
    app.run(debug=True)