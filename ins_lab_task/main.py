from flask import Flask, redirect, request

app = Flask(__name__)

# Force HTTPS Redirection
@app.before_request
def before_request():
    if not request.is_secure:
        url = request.url.replace('http://', 'https://', 1)
        return redirect(url, code=301)

@app.route('/')
def dashboard():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Secure Admin Portal</title>
        <style>
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f7f6; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
            .card { background: white; padding: 40px; border-radius: 15px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); text-align: center; border-top: 5px solid #2ecc71; }
            h1 { color: #2c3e50; }
            .status { background: #e8f5e9; color: #2e7d32; padding: 10px; border-radius: 5px; font-weight: bold; margin: 20px 0; }
            .lock-icon { font-size: 50px; }
        </style>
    </head>
    <body>
        <div class="card">
            <div class="lock-icon">🔒</div>
            <h1>SSL Implementation Lab</h1>
            <div class="status">HTTPS Connection Verified</div>
            <p><strong>Encryption:</strong> AES-256 (TLS 1.3)</p>
            <p><strong>Certificate Status:</strong> Self-Signed (Academic Project)</p>
            <hr>
            <p style="color: #7f8c8d; font-size: 12px;">Sensitive data is currently being tunneled through an encrypted layer.</p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=443, ssl_context=('cert.pem', 'key.pem'))