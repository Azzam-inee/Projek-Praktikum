from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return {"message": "Flask jalan cuy ✔"}

if __name__ == "__main__":
    app.run(debug=True)