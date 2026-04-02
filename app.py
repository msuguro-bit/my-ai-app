from flask import Flask, render_template
import os

app = Flask(__name__, template_folder='.')

@app.route('/')
def index():
    # index.htmlを表示するだけ
    return render_template('index.html')

if __name__ == '__main__':
    # Docker環境（Container）で動かすための設定
    app.run(host='0.0.0.0', port=5000, debug=True)