
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>My Cloud Web Application</title>
    </head>
    <body style="text-align:center; padding:100px; background-color:lightblue;">
        <h1>Welcome to My Cloud Web Application!</h1>
        <p>Successfully deployed using Python Flask on Render.</p>
        <h3>Cloud Computing Lab 3</h3>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True)
