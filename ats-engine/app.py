from flask import Flask, request, jsonify
from scorer import calculate_ats_score

app = Flask(__name__)

@app.route('/score', methods=['POST'])
def score_resume():
    data = request.get_json()
    if not data or 'resume_text' not in data or 'jd_text' not in data:
        return jsonify({"error": "Missing resume_text or jd_text parameter"}), 400
        
    resume_text = data.get('resume_text')
    jd_text = data.get('jd_text')
    
    score = calculate_ats_score(resume_text, jd_text)
    
    return jsonify({
        "score": score,
        "message": "ATS scoring engine matched keywords successfully.",
        "status": "EXCELLENT MATCH! 🚀" if score >= 90 else "STRONG MATCH ✅" if score >= 75 else "NEEDS IMPROVEMENT ❌"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
