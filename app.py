from flask import Flask, request, send_file
import pandas as pd
import numpy as np
import os
from topsis_package.topsis import topsis
import re

app = Flask(__name__)

@app.route('/topsis', methods=['POST'])
def calculate():
    file = request.files['file']
    weights = request.form['weights']
    impacts = request.form['impacts']
    email = request.form['email']

    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return "Invalid email format", 400

    file.save("input.csv")

    try:
        topsis("input.csv", weights, impacts, "result.csv")
        return send_file("result.csv", as_attachment=True)
    except Exception as e:
        return str(e), 400

if __name__ == '__main__':
    app.run(debug=True)
