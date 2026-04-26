# AWS Observability and Incident Management System

## Overview

This project implements a monitoring and incident response system on AWS, combined with a cost monitoring workflow.

It demonstrates how to:

* Monitor infrastructure using CloudWatch
* Trigger alerts using SNS
* Automate recovery using Lambda
* Track costs using Cost Explorer
* Schedule tasks using EventBridge

The system is designed to reflect how real-world DevOps environments handle detection, response, and optimization.

---

## Architecture

### Infrastructure Monitoring Flow

EC2 → CloudWatch → SNS → Lambda (Auto Recovery) → EC2
→ Email Notification

### Cost Monitoring Flow

EventBridge → Lambda (Cost Monitor) → Cost Explorer → SNS → Email

---

## AWS Services Used

* Amazon EC2 (Compute)
* Amazon CloudWatch (Monitoring and alarms)
* Amazon SNS (Alert routing)
* AWS Lambda (Automation)
* Amazon EventBridge (Scheduling)
* AWS Cost Explorer (Billing data)

---

## System Workflow

### Infrastructure Monitoring and Recovery

1. An EC2 instance runs the application
2. CloudWatch monitors CPU utilization
3. An alarm is triggered when the threshold is exceeded
4. SNS publishes a notification
5. Lambda is triggered for automated recovery
6. The Lambda function reboots the EC2 instance
7. An email notification is sent

---

### Cost Monitoring

1. EventBridge triggers the cost monitoring Lambda on a schedule
2. Lambda retrieves cost data from Cost Explorer
3. Cost is filtered using resource tags
4. SNS publishes a notification if required
5. Email alert is delivered

---

## Setup Instructions

### 1. Create CloudWatch Alarm

* Navigate to CloudWatch → Alarms → Create Alarm
* Select metric: EC2 → CPUUtilization
* Configure threshold (example):
  CPU > 70%
* Set action: Send notification to SNS

---

### 2. Create SNS Topic

* Navigate to SNS → Topics → Create Topic
* Type: Standard
* Add subscription:

  * Protocol: Email
  * Confirm the subscription via email

---

### 3. Create Auto Recovery Lambda

* Navigate to Lambda → Create Function
* Runtime: Python
* Add the auto recovery function

Required IAM permissions:

* ec2:RebootInstances
* logs:*

---

### 4. Attach SNS Trigger to Lambda

* Open Lambda → Add Trigger
* Select SNS
* Choose the topic created earlier

---

### 5. Create EventBridge Rule

* Navigate to EventBridge → Rules → Create Rule
* Rule type: Schedule
* Example expression:
  rate(1 day)
* Set target:
  Cost Monitoring Lambda

---

### 6. Create Cost Monitoring Lambda

* Runtime: Python
* Add Cost Explorer logic

Required IAM permissions:

* ce:GetCostAndUsage
* logs:*

---

### 7. Configure Cost Alert Flow

* Lambda processes cost data
* Publish results to SNS
* SNS sends email notification

---

## Security Considerations

Sensitive values are replaced with placeholders:

* <YOUR_INSTANCE_ID>
* <PROJECT_NAME>
* <ENVIRONMENT>  

Avoid exposing:

* AWS account IDs
* Resource identifiers
* Credentials

---

## Key Features

* Real-time infrastructure monitoring
* Automated incident recovery
* Scheduled cost tracking
* Alert notifications via SNS
* Tag-based cost filtering

---

## Learning Outcomes

* Understanding of monitoring systems in AWS
* Event-driven architecture design
* Automation using Lambda
* Cost optimization techniques

---

## Future Improvements

* Integration with Slack or other notification systems
* Multi-instance monitoring
* Severity-based alert classification
* Auto-scaling instead of instance reboot

---

## Conclusion

This project demonstrates a structured approach to building a monitoring and incident management system using AWS services. It combines detection, alerting, automated response, and cost visibility into a single workflow.

