
import os
import re
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Telegram User Hunt</title>
<style>
*{box-sizing:border-box}
body{
 margin:0;background:#090d18;color:white;
 font-family:Arial,sans-serif;
 display:flex;justify-content:center;
 align-items:center;min-height:100vh;padding:20px
}
.panel{
 width:100%;max-width:450px;
 background:#151d30;padding:28px;
 border:1px solid #293650;border-radius:20px;
 box-shadow:0 10px 40px #0008
}
h1{text-align:center;color:#36a9ff}
p{text-align:center;color:#aab7ce}
input{
 width:100%;padding:15px;margin:15px 0;
 border-radius:10px;border:1px solid #394b68;
 background:#0b1324;color:white;font-size:16px;
 direction:ltr
}
button{
 width:100%;padding:15px;border:0;
 border-radius:10px;background:#168de2;
 color:white;font-size:17px;font-weight:bold
}
#result{
 margin-top:20px;padding:15px;
 background:#0b1324;border-radius:10px;
 text-align:center;line-height:2
}
small{color:#8594ad;display:block;text-align:center;margin-top:20px}
</style>
</head>
<body>
<div class="panel">
<h1>TELEGRAM USER HUNT</h1>
<p>أداة التحقق من أسماء المستخدمين العامة</p>
<form id="searchForm">
<input id="username" placeholder="@username" maxlength="32" required>
<button type="submit">تحقق من الاسم</button>
</form>
<div id="result">أدخل اسم مستخدم للبدء</div>
<small>أداة معلومات عامة - لا تكشف البيانات الخاصة</small>
</div>
<script>
document.getElementById('searchForm').onsubmit=async function(e){
 e.preventDefault();
 let name=document.getElementById('username').value;
 let box=document.getElementById('result');
 box.textContent='جارٍ التحقق...';
 try{
  let r=await fetch('/api/check?username='+encodeURIComponent(name));
  let d=await r.json();
  box.textContent=d.message;
 }catch(e){
  box.textContent='حدث خطأ أثناء الاتصال';
 }
};
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/health")
def health():
    return jsonify({"status": "online"})

@app.route("/api/check")
def check():
    username = request.args.get("username", "").strip().lstrip("@")

    if not re.fullmatch(r"[A-Za-z0-9_]{5,32}", username):
        return jsonify({
            "status": "error",
            "message": "اسم المستخدم غير صالح. استخدم 5 إلى 32 حرفاً أو رقماً أو _"
        }), 400

    return jsonify({
        "status": "ok",
        "username": "@" + username,
        "message": "صيغة اسم المستخدم صحيحة: @" + username +
                   "\\nهذا لا يؤكد أن الحساب موجود أو أن الاسم متاح."
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
  
