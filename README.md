AWS Cloud Infrastructure Monitoring \& Automated Alert System

1. Project Overview
This project demonstrates an AWS-based cloud infrastructure monitoring system that monitors EC2 instance health using Amazon CloudWatch.
It collects server memory and disk utilization metrics, detects abnormal usage through CloudWatch alarms, sends notifications using Amazon SNS, and invokes an AWS Lambda function for automated diagnostic processing.
The project demonstrates practical knowledge of AWS monitoring, alerting, IAM permissions, serverless automation, and cloud cost management.

2. Problem Statement
Cloud servers require continuous monitoring to identify resource utilization issues.
Without proper monitoring, high memory or disk usage may affect application performance and server availability.
This project addresses the problem by implementing automated metric collection, threshold-based alarms, and Lambda-based diagnostic processing.

3. AWS Services Used

| AWS Service | Purpose |

|---|---|

| Amazon EC2 | Hosts the Linux monitoring server |

| AWS IAM | Provides permissions to the EC2 instance |

| Amazon CloudWatch | Collects and monitors server metrics |

| CloudWatch Agent | Collects memory and disk utilization |

| CloudWatch Alarms | Detects threshold violations |

| Amazon SNS | Sends alarm notifications |

| AWS Lambda | Processes alarm notifications |

| Amazon CloudWatch Logs | Stores Lambda execution logs |

4. Project Architecture

![AWS Cloud Monitoring Architecture](architecture/AWS-Cloud-Monitoring-Architecture.png)

```text

         Amazon EC2 Instance

          (Amazon Linux 2023)

                  |

                  |

           CloudWatch Agent

                  |

                  |

            Amazon CloudWatch

             /           \\

            /             \\

     Memory Metrics     Disk Metrics

            |               |

            |               |

      Memory Alarm      Disk Alarm

            \\               /

             \\             /

              Amazon SNS

                  |

                  |


                  |

                  |

         Diagnostic Processing

                  |

                  |

            CloudWatch Logs

```

5. Implementation Details
Step 1: EC2 Instance Setup
\- Launched an Amazon Linux 2023 EC2 instance.
\- Selected t3.micro instance type.
\- Configured SSH access.
\- Connected to the instance using PuTTY.

Step 2: IAM Role Configuration
\- Created an IAM role for EC2.
\- Attached the CloudWatchAgentServerPolicy.
\- Associated the IAM role with the EC2 instance.

Step 3: CloudWatch Agent Installation
\- Installed the Amazon CloudWatch Agent.
\- Configured metric collection at 5-minute intervals.
\- Enabled memory and disk utilization monitoring.

Step 4: CloudWatch Metrics
Configured the following metrics:
\- mem\_used\_percent
\- disk\_used\_percent

Custom metrics were collected under the CWAgent namespace.

Step 5: CloudWatch Alarms
Created two metric alarms:
\*\*High-Memory-Usage-Alarm\*\*
\- Metric: mem\_used\_percent
\- Threshold: Greater than 85%
\- Evaluation period: 5 minutes

\*\*High-Disk-Usage-Alarm\*\*
\- Metric: disk\_used\_percent
\- Threshold: Greater than 80%
\- Evaluation period: 5 minutes

Step 6: SNS Configuration
\- Created an SNS Standard topic named cloud-monitoring-alerts.
\- Configured an AWS Lambda subscription.
\- Connected CloudWatch alarm actions to the SNS topic.

Step 7: Lambda Automation
Created a Python-based Lambda function named cloud-monitoring-automation.

The function:
\- Receives SNS alarm notifications.
\- Extracts alarm details.
\- Identifies the alarm name and state.
\- Performs rule-based diagnostic processing.
\- Writes execution details to CloudWatch Logs.

Step 8: Integration Testing
Successfully tested the following integration:
CloudWatch Alarm → SNS → Lambda → CloudWatch Logs
Triggered a memory alarm to verify the notification flow and confirmed that the Lambda function processed the alarm event.

6. Testing Results
| Component | Result |

|---|---|

| EC2 Instance | Successfully launched |

| IAM Role | Configured |

| CloudWatch Agent | Installed and running |

| Memory Metrics | Verified |

| Disk Metrics | Verified |

| Memory Alarm | Trigger tested |

| Disk Alarm | Configured |

| SNS Topic | Successfully tested |

| Lambda Function | Successfully executed |

| SNS-Lambda Integration | Verified |

7. Cost Management
Cost optimization was considered throughout the project.
\- Used a t3.micro EC2 instance.
\- Avoided NAT Gateway and unnecessary infrastructure.
\- Configured metric collection at 5-minute intervals.
\- Created an AWS Budget with a $5 monthly budget.
\- Stopped the EC2 instance after testing.

Note: Stopping EC2 does not eliminate all AWS charges. EBS storage, CloudWatch alarms, logs, and other retained resources may still incur charges.

8. Current Limitations
\- Diagnostic processing currently uses predefined Python rules.
\- Actual AI-based analysis has not yet been implemented.
\- Automatic server remediation has not yet been implemented.
\- The project currently monitors memory and disk utilization only.

9. Future Enhancements
\- Integrate an AI model for intelligent incident analysis.
\- Implement automated remediation workflows.
\- Add CPU utilization monitoring.
\- Create a monitoring dashboard.
\- Improve alerting and incident reporting.

10. Skills Demonstrated
\- AWS Cloud Infrastructure
\- Amazon EC2
\- AWS IAM
\- Amazon CloudWatch
\- CloudWatch Agent
\- CloudWatch Alarms
\- Amazon SNS
\- AWS Lambda
\- Python
\- Serverless Automation
\- Cloud Monitoring
\- Troubleshooting
\- AWS Cost Management

11. Conclusion
This project demonstrates a practical AWS cloud monitoring and alert-processing workflow.
It provides hands-on experience with infrastructure monitoring, metric collection, alarm configuration, event-driven automation, and serverless integration.
The project establishes a foundation for future AI-driven monitoring and self-healing capabilities.

## AI Incident Analysis

The project integrates Amazon Bedrock with the AWS Lambda monitoring workflow using the Amazon Nova Micro foundation model.
When a CloudWatch alarm enters the ALARM state:
1. Lambda receives the alarm notification through SNS.
2. Incident details are prepared for AI analysis.
3. Amazon Nova Micro is invoked through the Bedrock Runtime API.
4. AI generates an incident diagnosis and recommended recovery steps.
5. The analysis is written to CloudWatch Logs.

**Note:** AI model invocation is implemented, but successful AI response generation is currently limited by the Amazon Bedrock daily token quota.

Safe Self-Healing Logic

The Lambda function includes controlled recovery logic for memory alarms.

- Checks the EC2 instance state before recovery.
- Skips recovery if the EC2 instance is stopped.
- Uses a dry-run safety lock by default.
- Supports an explicitly enabled EC2 reboot action for a running instance.
- Disk alarms generate diagnostic recommendations without automatic reboot.

Automatic reboot is disabled by default.

Testing Results

| Test | Result |
|---|---|
| Memory alarm processing | Successful |
| Stopped EC2 state detection | Successful |
| Safe recovery skip | Successful |
| Disk alarm processing | Successful |
| AI model invocation | Quota limited |
| Actual EC2 reboot | Not tested |

Current Limitations

- Amazon Nova Micro response generation is pending successful quota availability.
- Actual EC2 reboot recovery has not been tested.
- Self-healing currently uses controlled, rule-based logic.

Future Improvements

- Complete AI incident analysis testing.
- Add additional recovery actions.
- Implement recovery verification.
- Improve alert handling and incident reporting.
- Add more intelligent infrastructure diagnostics.

