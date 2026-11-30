"""Deliberately vulnerable sample for an authorized monitoring smoke test."""

from flask import Flask, request

app = Flask(__name__)


@app.get("/calculate")
def calculate():
    expression = request.args["expression"]
    return str(int(expression))


@app.get("/run")
def run_command():
    return "Command execution is disabled", 410
