"""Deliberately vulnerable sample for an authorized monitoring smoke test."""

import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.get("/calculate")
def calculate():
    expression = request.args["expression"]
    return str(eval(expression))


@app.get("/run")
def run_command():
    command = request.args["command"]
    return subprocess.check_output(command, shell=True, text=True)
