"""Public educational guides for common service questions."""
from flask import render_template

from zyambo.views import app_views


@app_views.route('/zyambo/guides/', methods=['GET'], strict_slashes=False)
def guides() -> str:
    """Display the guides index."""
    return render_template('guides.html')


@app_views.route('/zyambo/guides/music/', methods=['GET'], strict_slashes=False)
def music_guide() -> str:
    """Answer common music tutoring and education questions."""
    return render_template('guide-music.html')


@app_views.route('/zyambo/guides/investigations/', methods=['GET'], strict_slashes=False)
def investigations_guide() -> str:
    """Answer common private investigation questions."""
    return render_template('guide-investigations.html')


@app_views.route('/zyambo/guides/digital-payments/', methods=['GET'], strict_slashes=False)
def digital_payments_guide() -> str:
    """Answer common digital payments questions for Zambian businesses."""
    return render_template('guide-digital-payments.html')
