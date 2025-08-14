from flask import Flask, render_template, request, redirect, url_for, flash
import string, random

app = Flask(__name__)
app.secret_key = 'your_secret_key'

url_db = {}

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@app.route('/', methods=['GET', 'POST'])
def index():
    short_url = None
    if request.method == 'POST':
        long_url = request.form['long_url']
        if long_url:
            code = generate_short_code()
            # Simple collision avoidance
            while code in url_db:
                code = generate_short_code()
            url_db[code] = long_url
            short_url = request.host_url + code
        else:
            flash('Please enter a valid URL.')
    return render_template("index.html", short_url=short_url)

@app.route('/<code>')
def redirect_short_url(code):
    if code in url_db:
        return redirect(url_db[code])
    return 'Invalid short URL', 404

if __name__ == '__main__':
    app.run(debug=True)
