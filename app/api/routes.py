from flask import render_template
from flask_login import current_user
from . import api

@api.route("/", methods=["GET", "POST"])
def api():
	return render_template('api.html')