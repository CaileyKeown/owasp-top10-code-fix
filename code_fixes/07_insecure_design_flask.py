from flask import Flask, request
from werkzeug.security import generate_password_hash
from datetime import datetime

app = Flask(__name__)

@app.route('/reset-password', methods=['POST'])
def reset_password():
    token = request.form['token']
    new_password = request.form['new_password']

    reset_request = PasswordResetToken.query.filter_by(token=token, used=False).first()

    if not reset_request:
        return 'Invalid token', 400

    if reset_request.expires_at < datetime.utcnow():
        return 'Token expired', 400

    user = User.query.filter_by(email=reset_request.email).first()

    if not user:
        return 'User not found', 404

    user.password = generate_password_hash(new_password)
    reset_request.used = True
    db.session.commit()

    return 'Password reset successful'