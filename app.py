from flask import Flask
app=Flask(__name__)
@app.route('/welcome')

def welcome():
    return"<center><big> Welcome to Flaskapp </big> </center>"
@app route('/')
def home():
    return render_templete("home.html")
if __name__ == '__main__':
    app.run(debug=True)
