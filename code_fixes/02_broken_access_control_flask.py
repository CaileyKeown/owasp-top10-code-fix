from flask import Flask, jsonify, abort
from flask_login import login_required, current_user

app = Flask(__name__)

@app.route('/account/<user_id>')
@login_required
def get_account(user_id):
    # Only allow users to access their own account
    # unless they are an admin
    if str(current_user.id) != str(user_id) and current_user.role != 'admin':
        abort(403)

    user = db.query(User).filter_by(id=user_id).first()

    if not user:
        abort(404)

    return jsonify(user.to_dict())