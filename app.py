import os
import platform

from flask import Flask

app = Flask(__name__)


@app.get("/")
def index():
    return (
        "<h1>example-flask na UQBITZ</h1><p>segundo deploy</p>"
        f"<p>python {platform.python_version()}</p>"
        f"<p>porta {os.environ.get('PORT', '?')}</p>"
    )
