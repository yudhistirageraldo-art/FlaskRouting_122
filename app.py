from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    name = None
    if request.method == 'POST':
        name = request.form.get('nm')
    return render_template('login.html', name=name)

if __name__ == '__main__':
    app.run(debug=True)