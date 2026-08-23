""" about view"""
from zyambo.views import app_views
from flask import redirect, url_for
from datetime import datetime

@app_views.route('/zyambo/software-engineer/', methods=['GET'], strict_slashes=False)
def software_engineer() -> str:
    """ 
    My SE journey
    """
    return redirect(url_for('app_views.about'), code=301)
