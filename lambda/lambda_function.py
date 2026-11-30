
import json
import boto3
import os
from datetime import datetime, timezone

REGION = "ap-southeast-2"
INSTANCE_ID = "i-0c4b6dcd88ca47bf6"

bedrock = boto3.client("bedrock-runtime", region_name=REGION)
ec2 = boto3.client("ec2", region_name=REGION)

MODEL_ID = "amazon.nova-micro-v1:0"

# Safety lock: automatic recovery disabled by default
ENABLE_SELF_HEALING = (
    os.environ.get("ENABLE_SELF_HEALING", "false").lower() == "true"
)


def analyze_incident(alarm_name, alarm_state, reason):

    prompt = f"""
    You are an AWS Cloud Monitoring AI assistant.

    Analyze this incident:
    Alarm: {alarm_name}
    State: {alarm_state}
    Reason: {reason}

    Explain the likely issue, possible causes,
    investigation steps and safest recovery recommendation.
    Do not claim any action was executed.
    """

    response = bedrock.converse(
        modelId=MODEL_ID,
        messages=[
            {
                "role": "user",
                "content": [{"text": prompt}]
            }
        ],
        inferenceConfig={
            "maxTokens": 300,
            "temperature": 0.2
        }
    )

    return response["output"]["message"]["content"][0]["text"]


def self_healing():

    print("Checking EC2 instance:", INSTANCE_ID)

    response = ec2.describe_instances(
        InstanceIds=[INSTANCE_ID]
    )

    instance = response["Reservations"][0]["Instances"][0]
    state = instance["State"]["Name"]

    print("Current EC2 state:", state)

    if state != "running":
        print("SELF-HEALING SKIPPED: EC2 is not running.")
        return

    if not ENABLE_SELF_HEALING:
        print("DRY RUN: Automatic reboot is disabled.")
        return

    print("Executing approved recovery action: EC2 reboot")

    ec2.reboot_instances(
        InstanceIds=[INSTANCE_ID]
    )

    print("EC2 reboot request submitted.")


def lambda_handler(event, context):

    print("AI Cloud Monitoring System Started")

    message = event["Records"][0]["Sns"]["Message"]
    alarm = json.loads(message)

    alarm_name = alarm.get("AlarmName", "Unknown")
    alarm_state = alarm.get("NewStateValue", "Unknown")
    reason = alarm.get("NewStateReason", "No reason provided")

    print("Alarm Name:", alarm_name)
    print("Alarm State:", alarm_state)
    print("Reason:", reason)

    if alarm_state == "ALARM":

        print("ALERT DETECTED!")

        try:
            ai_analysis = analyze_incident(
                alarm_name,
                alarm_state,
                reason
            )
            print("AI INCIDENT ANALYSIS:")
            print(ai_analysis)

        except Exception as error:
            print("AI analysis unavailable:", str(error))
            print("Continuing with rule-based recovery checks.")

        if "Memory" in alarm_name:
            self_healing()

        elif "Disk" in alarm_name:
            print("Disk issue detected.")
            print("Recommendation: Investigate large files.")
            print("Automatic reboot is not recommended for disk alarms.")

        else:
            print("Unknown alarm. Manual investigation required.")

    print(
        "Execution Time:",
        datetime.now(timezone.utc).isoformat()
    )

    return {
        "statusCode": 200,
        "body": json.dumps("Incident processed successfully")
    }
