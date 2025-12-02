#DAY 6
from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1> i am home page </h1>
    <h2> ia am running in flask</h2>
    """
@app.route("/about")
def about():
    return """
    <h1> i am about page </h1>
    <h2> ia am running in flask</h2>
    """
from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>I am home page</h1>
    <h2>I am running in flask</h2>
    """

@app.route("/about")
def about():
    return """
    <h1>I am about page</h1>
    <h2>I am running in flask</h2>
    """
    
@app.route("/resume")    
def about():
    return ""

if __name__=='__main__':
    app.run(debug=True)