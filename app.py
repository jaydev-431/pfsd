from flask import Flask, render_template
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

@app.route('/')
def index():
    df = pd.read_csv('students.csv')

    names = df['Name']
    marks = df['Marks']

    plt.figure()
    plt.bar(names, marks)
    plt.xlabel('Students')
    plt.ylabel('Marks')
    plt.title('Student Performance')

    if not os.path.exists('static'):
        os.makedirs('static')

    chart_path = 'static/chart.png'
    plt.savefig(chart_path)
    plt.close()

    return render_template('index.html', chart=chart_path)

if __name__ == '__main__':
    app.run(debug=True)