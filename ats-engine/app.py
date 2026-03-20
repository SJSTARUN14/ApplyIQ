from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/score', methods=['POST'])
def score_resume():
    return jsonify({"score": 90, "message": "ATS scoring engine"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
