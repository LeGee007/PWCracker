from flask import Flask, request, session, redirect, render_template_string

app = Flask(__name__)
app.secret_key = 'secret123'

PASSWORD = "IsroilovAmin.0625"  # o'zingiz xohlagan parolni yozing

LOGIN_HTML = """
<!DOCTYPE html>
<html>
<head>
  <title>Login</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { background: #1a1a2e; display: flex; justify-content: center; align-items: center; height: 100vh; font-family: Arial; }
    .card { background: #16213e; padding: 40px; border-radius: 12px; width: 360px; box-shadow: 0 8px 32px rgba(0,0,0,0.4); }
    h2 { color: #e94560; text-align: center; margin-bottom: 30px; }
    input { width: 100%; padding: 12px; margin-bottom: 16px; border: 1px solid #0f3460; border-radius: 8px; background: #0f3460; color: white; font-size: 15px; }
    button { width: 100%; padding: 12px; background: #e94560; color: white; border: none; border-radius: 8px; font-size: 16px; cursor: pointer; }
    button:hover { background: #c73652; }
    .error { color: #e94560; text-align: center; margin-bottom: 16px; font-size: 14px; }
  </style>
</head>
<body>
  <div class="card">
    <h2>🔐 Login</h2>
    {% if error %}<p class="error">{{ error }}</p>{% endif %}
    <form method="POST">
      <input type="password" name="password" id="password" placeholder="Parol kiriting..." autofocus>
      <button type="submit">Kirish</button>
    </form>
  </div>
</body>
</html>
"""

DASHBOARD_HTML = """
<!DOCTYPE html>
<html>
<head>
  <title>Dashboard</title>
  <style>
    body { background: #1a1a2e; display: flex; justify-content: center; align-items: center; height: 100vh; font-family: Arial; }
    .card { background: #16213e; padding: 40px; border-radius: 12px; text-align: center; color: white; }
    h2 { color: #4ecca3; margin-bottom: 16px; }
    a { color: #e94560; text-decoration: none; }
  </style>
</head>
<body>
  <div class="card">
    <h2>✅ Muvaffaqiyatli kirildi!</h2>
    <p>Xush kelibsiz.</p><br>
    <a href="/logout">Chiqish</a>
  </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def login():
    if session.get('logged_in'):
        return redirect('/dashboard')
    error = None
    if request.method == 'POST':
        pwd = request.form.get('password', '')
        if pwd == PASSWORD:
            session['logged_in'] = True
            return redirect('/dashboard')
        error = "Parol notogri!"
        return render_template_string(LOGIN_HTML, error=error), 200
    return render_template_string(LOGIN_HTML, error=error)

@app.route('/dashboard')
def dashboard():
    if not session.get('logged_in'):
        return redirect('/')
    return render_template_string(DASHBOARD_HTML)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    print("=" * 40)
    print("  Server: http://localhost:5000")
    print(f"  Parol: {PASSWORD}")
    print("=" * 40)
    app.run(debug=False)
