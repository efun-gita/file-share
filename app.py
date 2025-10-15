import os
import uuid
from flask import Flask, request, send_from_directory, render_template

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home():
    return render_template('upload.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        file_id = str(uuid.uuid4())[:8]  # 生成8位编号
        filename = f"{file_id}_{file.filename}"
        file.save(os.path.join(UPLOAD_FOLDER, filename))
        return f"上传成功！你的下载编号是：<b>{file_id}</b> <br> 使用编号到 /download 下载文件"
    return "上传失败"

@app.route('/download', methods=['GET', 'POST'])
def download_file():
    if request.method == 'POST':
        file_id = request.form.get('file_id')
        for filename in os.listdir(UPLOAD_FOLDER):
            if filename.startswith(file_id + "_"):
                return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)
        return "编号不存在！"
    return render_template('download.html')

if __name__ == '__main__':
    app.run(debug=True)
