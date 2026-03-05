from flask import Flask

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return "<h1>Flask is running successfully on mobile test!</h1>"

# Test page
@app.route("/test")
def test():
    return "<h2>This is a test route.</h2>"

# Catch all unknown URLs
@app.errorhandler(404)
def page_not_found(e):
    return "<h3>Page not found. Try / or /test</h3>", 404


if __name__ == "__main__":
    app.run(debug=True)
