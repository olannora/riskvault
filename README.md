# RiskVault

Cloud-Based Cybersecurity Risk Management System

## Project Overview

RiskVault is a cloud-based application designed to record,
assess, and manage information security risks.

The system calculates risk scores based on likelihood
and impact, helping users prioritize risk mitigation.

## Selected Track

Track A - Cloud VM

## AWS Services

- Amazon EC2
- Amazon RDS MySQL
- Amazon VPC
- AWS IAM
- AWS Systems Manager

## Technology Stack

- Python
- Flask
- MySQL
- Git and GitHub

## Data Entity

SecurityRisk

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /risks | Create risk |
| GET | /risks | Read risks |
| PUT | /risks/{id} | Update risk |
| DELETE | /risks/{id} | Delete risk |

## Risk Assessment

Risk Score = Likelihood x Impact

- Low: 1-4
- Medium: 5-9
- High: 10-16
- Critical: 17-25

## Deployment Plan

1. Launch an EC2 instance in us-east-1.
2. Attach the existing LabInstanceProfile.
3. Create an Amazon RDS MySQL database.
4. Restrict database access to the EC2 security group.
5. Install Python dependencies on EC2.
6. Configure database environment variables.
7. Initialize the database schema.
8. Run the Flask application.
9. Test database connectivity and CRUD endpoints.
10. Save evidence before ending the sandbox session.

## Security Considerations

- Non-public RDS database.
- Restricted database security group.
- Local-only API testing.
- No credentials stored in the repository.
- Synthetic data for testing.

## Environment

AWS Academy Cloud Foundations Sandbox

Region: us-east-1

## Project Status

Week 12 - Architecture and Initial AWS Setup
