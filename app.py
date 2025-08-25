from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Backend شغال كويس!"

@app.route('/process', methods=['POST'])
def process_video():
    # هنا هتحط كود تقسيم الفيديوهات (MoviePy) لاحقاً
    return jsonify({"status": "success", "message": "الفيديو اتعالج بنجاح"})
    
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
