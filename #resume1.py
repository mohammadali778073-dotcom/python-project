#resume1
from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
    return"""<html>
    <head>
        <title>Resume - Sanjay Kumar</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f4f4f9;
                margin: 0;
                padding: 0;
            }
            .container {
                width: 60%;
                margin: auto;
                background: white;
                padding: 20px;
                margin-top: 30px;
                border-radius: 10px;
                box-shadow: 0px 0px 10px rgba(0,0,0,0.2);
            }
            h1 {
                color: #333;
                text-align: center;
            }
            .section-title {
                font-size: 20px;
                margin-top: 20px;
                color: #444;
                border-bottom: 2px solid #ddd;
                padding-bottom: 5px;
            }
            p {
                font-size: 16px;
                color: #555;
            }
            ul {
                font-size: 16px;
            }
        </style>
    </head>

    <body>
        <div class="container">
            <h1>Sanjay Kumar</h1>
            <p><strong>Phone:</strong> 6299943151</p>
            <p><strong>Email:</strong> Sanjaykne79@gmail.com</p>

            <div class="section-title">Skills</div>
            <ul>
                <li>C Programming</li>
                <li>Java</li>
                <li>Python</li>
            </ul>

            <div class="section-title">Interests</div>
            <ul>
                <li>Music</li>
                <li>Art</li>
            </ul>
        </div>
    </body>
    </html>
    """

@app.route("/about")
def abouta():
    return """
<h1/> i am home page</h1>
<h2> i running page </h2>"""
if __name__ == "__main__":
    app.run(debug=True)
