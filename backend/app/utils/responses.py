from flask import jsonify


def json_response(payload=None, status=200):
    body = payload if payload is not None else {}
    return jsonify(body), status
