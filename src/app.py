import os

import pymysql
from flask import Flask, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)


# DATABASE CONNECTION
def get_db_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "riskvault"),
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=5,
        ssl_ca=os.environ["DB_SSL_CA"],
        ssl_verify_cert=True,
        ssl_verify_identity=True
    )


# RISK ASSESSMENT
def calculate_risk(likelihood, impact):
    score = likelihood * impact

    if score <= 4:
        level = "Low"
    elif score <= 9:
        level = "Medium"
    elif score <= 16:
        level = "High"
    else:
        level = "Critical"

    return score, level


# INPUT VALIDATION
def validate_risk(data):
    if not isinstance(data, dict):
        return "Invalid JSON request"

    required_fields = [
        "asset_name",
        "threat",
        "vulnerability",
        "likelihood",
        "impact",
        "mitigation"
    ]

    for field in required_fields:
        if field not in data:
            return f"Missing field: {field}"

    for field in [
        "asset_name",
        "threat",
        "vulnerability",
        "mitigation"
    ]:
        if not isinstance(data[field], str):
            return f"{field} must be text"

        if not data[field].strip():
            return f"{field} cannot be empty"

    if len(data["asset_name"]) > 100:
        return "Asset name is too long"

    if len(data["threat"]) > 150:
        return "Threat is too long"

    for field in ["likelihood", "impact"]:
        if type(data[field]) is not int:
            return f"{field} must be an integer"

        if not 1 <= data[field] <= 5:
            return f"{field} must be between 1 and 5"

    if data.get("status", "Open") not in [
        "Open",
        "In Progress",
        "Mitigated"
    ]:
        return "Invalid risk status"

    return None


# HOME ENDPOINT
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": "RiskVault",
        "description": "Cybersecurity Risk Management API",
        "status": "Running"
    })


# DATABASE CONNECTIVITY TEST
@app.route("/health", methods=["GET"])
def health():
    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1 AS connection_test")
                result = cursor.fetchone()

        return jsonify({
            "application": "RiskVault",
            "database": "Connected",
            "test_result": result
        })

    except pymysql.MySQLError:
        return jsonify({
            "database": "Connection failed"
        }), 503


# CREATE RISK
@app.route("/risks", methods=["POST"])
def create_risk():
    data = request.get_json(silent=True)
    error = validate_risk(data)

    if error:
        return jsonify({"error": error}), 400

    score, level = calculate_risk(
        data["likelihood"],
        data["impact"]
    )

    sql = """
        INSERT INTO security_risks
        (asset_name, threat, vulnerability,
         likelihood, impact, risk_score,
         risk_level, mitigation, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(sql, (
                data["asset_name"],
                data["threat"],
                data["vulnerability"],
                data["likelihood"],
                data["impact"],
                score,
                level,
                data["mitigation"],
                data.get("status", "Open")
            ))

            risk_id = cursor.lastrowid

        connection.commit()

    return jsonify({
        "message": "Risk created successfully",
        "id": risk_id,
        "risk_score": score,
        "risk_level": level
    }), 201


# READ RISKS
@app.route("/risks", methods=["GET"])
def read_risks():
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT * FROM security_risks
                ORDER BY id DESC
            """)
            risks = cursor.fetchall()

    return jsonify(risks)


# UPDATE RISK
@app.route("/risks/<int:risk_id>", methods=["PUT"])
def update_risk(risk_id):
    data = request.get_json(silent=True)
    error = validate_risk(data)

    if error:
        return jsonify({"error": error}), 400

    score, level = calculate_risk(
        data["likelihood"],
        data["impact"]
    )

    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id FROM security_risks WHERE id=%s",
                (risk_id,)
            )

            if not cursor.fetchone():
                return jsonify({
                    "error": "Risk not found"
                }), 404

            cursor.execute("""
                UPDATE security_risks
                SET asset_name=%s,
                    threat=%s,
                    vulnerability=%s,
                    likelihood=%s,
                    impact=%s,
                    risk_score=%s,
                    risk_level=%s,
                    mitigation=%s,
                    status=%s
                WHERE id=%s
            """, (
                data["asset_name"],
                data["threat"],
                data["vulnerability"],
                data["likelihood"],
                data["impact"],
                score,
                level,
                data["mitigation"],
                data.get("status", "Open"),
                risk_id
            ))

        connection.commit()

    return jsonify({
        "message": "Risk updated successfully",
        "risk_score": score,
        "risk_level": level
    })


# DELETE RISK
@app.route("/risks/<int:risk_id>", methods=["DELETE"])
def delete_risk(risk_id):
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM security_risks WHERE id=%s",
                (risk_id,)
            )

            if cursor.rowcount == 0:
                return jsonify({
                    "error": "Risk not found"
                }), 404

        connection.commit()

    return jsonify({
        "message": "Risk deleted successfully"
    })


# ERROR HANDLER
@app.errorhandler(pymysql.MySQLError)
def database_error(error):
    app.logger.error("Database operation failed")

    return jsonify({
        "error": "Database operation failed"
    }), 500


# RUN APPLICATION
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
