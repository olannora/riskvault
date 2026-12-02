# RiskVault

Cloud-Based Cybersecurity Risk Management System

## 1. Project Overview

RiskVault is a cloud-based cybersecurity risk management application designed to record, assess, monitor, and manage information security risks.

The application provides REST API endpoints for managing security risk records and automatically calculates risk scores based on likelihood and impact to support risk prioritization and mitigation.

## 2. Selected Track

Track A — Amazon EC2 + Amazon RDS

## 3. Cloud Architecture

![RiskVault Architecture](docs/RiskVault_Architecture.drawio.png)

The application uses a two-tier cloud architecture consisting of an application layer hosted on Amazon EC2 and a database layer hosted on Amazon RDS MySQL.

Amazon EC2 runs the Flask REST API using Gunicorn, while Amazon RDS provides persistent database storage.

### AWS Services

| Service | Purpose |
|---|---|
| Amazon EC2 | Application hosting |
| Amazon RDS MySQL | Persistent database storage |
| Amazon VPC | Network isolation |
| Security Groups | Network access control |
| AWS IAM | AWS resource access management |

### Architecture Trade-offs

- EC2 provides flexibility and control over the application environment but requires manual server management.
- Amazon RDS simplifies database management and separates persistent storage from the application.
- Restricted network access improves security but requires correct network configuration for external API access.

## 4. Technology Stack

- Python 3.9
- Flask
- Gunicorn
- PyMySQL
- MySQL 8.4
- Python-dotenv
- Amazon Linux 2023
- Git and GitHub

## 5. Application Features

- Create cybersecurity risk records.
- Retrieve stored risk records.
- Update risk information and mitigation status.
- Delete risk records.
- Automatically calculate risk scores and risk levels.
- Validate incoming request data.
- Monitor database connectivity.
- Maintain persistent data after application restart.

## 6. Database Design

Database name: `riskvault`

Table name: `security_risks`

| Field | Data Type |
|---|---|
| id | INT, Primary Key |
| asset_name | VARCHAR(100) |
| threat | VARCHAR(150) |
| vulnerability | TEXT |
| likelihood | INT |
| impact | INT |
| risk_score | INT |
| risk_level | VARCHAR(20) |
| mitigation | TEXT |
| status | VARCHAR(20) |
| created_at | TIMESTAMP |

## 7. Risk Assessment

Risk Score = Likelihood × Impact

Likelihood and impact must be integers between 1 and 5.

| Risk Score | Risk Level |
|---|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 17–25 | Critical |

Supported risk statuses:

- Open
- In Progress
- Mitigated

## 8. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application status |
| GET | /health | Database connectivity check |
| POST | /risks | Create a risk record |
| GET | /risks | Retrieve risk records |
| PUT | /risks/{id} | Update a risk record |
| DELETE | /risks/{id} | Delete a risk record |

### Example Request

POST /risks

```json
{
  "asset_name": "Database Server",
  "threat": "Unauthorized Access",
  "vulnerability": "Weak Password",
  "likelihood": 4,
  "impact": 5,
  "mitigation": "Implement MFA and access control",
  "status": "Open"
}
```

### Example Response

HTTP 201 Created

```json
{
  "id": 1,
  "message": "Risk created successfully",
  "risk_level": "Critical",
  "risk_score": 20
}
```

## 9. Deployment Instructions

### AWS Infrastructure

1. Launch an Amazon Linux 2023 EC2 instance in us-east-1.
2. Create an Amazon RDS MySQL database.
3. Configure security groups to allow database connections from EC2.
4. Restrict application and administrative access to authorized sources.
5. Connect to the EC2 instance.

### Application Setup

Install required packages:

```bash
sudo dnf install -y git python3-pip mariadb105
```

Clone the repository:

```bash
git clone https://github.com/olannora/riskvault.git
cd riskvault/src
```

Create a Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

Download the Amazon RDS CA certificate bundle:

```bash
curl -o /home/ec2-user/global-bundle.pem https://truststore.pki.rds.amazonaws.com/global/global-bundle.pem
```

Configure environment variables:

```bash
cp .env.example .env
nano .env
chmod 600 .env
```

Required environment variables:

```env
DB_HOST=your-rds-endpoint
DB_PORT=3306
DB_USER=your-database-user
DB_PASSWORD=your-database-password
DB_NAME=riskvault
DB_SSL_CA=/home/ec2-user/global-bundle.pem
```

Initialize the database:

```bash
mysql -h YOUR_RDS_ENDPOINT -P 3306 -u admin -p < schema.sql
```

Start the application:

```bash
nohup gunicorn --bind 0.0.0.0:5000 --access-logfile - --error-logfile - app:app >> riskvault.log 2>&1 & echo $! > riskvault.pid
```

Verify application and database connectivity:

```bash
curl -i http://127.0.0.1:5000/
curl -i http://127.0.0.1:5000/health
```

## 10. Testing and Verification

| Test Scenario | Result | Status |
|---|---|---|
| Application status | HTTP 200 OK | PASS |
| Database connectivity | Connected | PASS |
| Create risk | HTTP 201 Created | PASS |
| Read risks | HTTP 200 OK | PASS |
| Update risk | HTTP 200 OK | PASS |
| Delete risk | HTTP 200 OK | PASS |
| Risk score calculation | Correct risk score and level | PASS |
| Data persistence | Data retained after application restart | PASS |
| Invalid input | HTTP 400 Bad Request | PASS |
| Malformed risk ID | HTTP 404 Not Found | PASS |
| Credential file protection | Restricted permissions and Git exclusion | PASS |
| Application failure | Connection refused after shutdown | PASS |
| Application recovery | HTTP 200 OK after restart | PASS |
| Application logging | Requests and lifecycle events recorded | PASS |
| External endpoint access | Connection timeout | NOT VERIFIED |

## 11. Security and Observability

Security measures implemented:

- Restricted network access through AWS security groups.
- Database credentials stored in environment variables.
- Credential file excluded from Git.
- Restricted `.env` file permissions using chmod 600.
- Parameterized SQL queries.
- Input validation and risk score range validation.
- TLS certificate and identity verification for database connections.
- Disabled Flask debug mode.
- Synthetic cybersecurity risk data used for testing.

Observability is provided through Gunicorn access and application logs.

Logs can be inspected using:

```bash
tail -n 20 riskvault.log
```

## 12. Persistence and Recovery

Data persistence was verified by creating a risk record, restarting the Gunicorn application, and retrieving the same record afterward.

Failure and recovery testing was performed by stopping the application, confirming that the endpoint became unavailable, restarting the application, and verifying successful database connectivity.

These tests demonstrate application-level recovery and persistent database storage.

## 13. Testing Evidence

Deployment and testing screenshots are available in the [evidence directory](evidence/).

The evidence includes:

- EC2 and RDS deployment.
- Database connectivity and schema verification.
- Application startup and health checks.
- CRUD API responses.
- Data persistence before and after restart.
- Security testing.
- Credential protection.
- Failure and recovery testing.
- Application logs.

## 14. Project Limitations

- External access to the EC2 API endpoint encountered connection timeouts during testing.
- Application functionality was successfully verified through HTTP requests executed directly on the deployed EC2 instance.
- The application currently provides REST API functionality without a graphical user interface.
- Authentication and HTTPS for external API clients are not implemented.
- AWS Academy Sandbox resources are temporary and subject to session restrictions.

## 15. Resource Cleanup

After completing testing and recording the demonstration:

1. Save all deployment and testing evidence.
2. Stop the Gunicorn application.
3. Verify that credentials are not included in the repository.
4. Stop or terminate the project EC2 instance.
5. Stop or delete the project RDS database as permitted by the sandbox.
6. Remove unnecessary project-specific resources.
7. End the AWS Academy Sandbox session.

## 16. Environment

AWS Academy Cloud Foundations Sandbox

Region: us-east-1 (N. Virginia)

## 17. Project Status

Week 14 — Final Implementation and Verification

The RiskVault application has been deployed on Amazon EC2 and integrated with Amazon RDS MySQL. CRUD functionality, database persistence, security controls, application logging, and failure/recovery scenarios have been tested successfully. External endpoint accessibility remains an unresolved limitation.

## 18. Repository

https://github.com/olannora/riskvault

## 19. Demo Video

https://drive.google.com/file/d/1ULroxP9TEuW_6XZ4Qzs0DAaVM9kivP5Z/view?usp=drive_link
