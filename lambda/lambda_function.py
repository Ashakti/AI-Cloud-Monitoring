
import json
from datetime import datetime, timezone

def lambda_handler(event, context):

    print("AI Cloud Monitoring System Started")

    try:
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
            print("Starting diagnostic analysis...")

            if "Memory" in alarm_name:
                print("Issue: High memory usage detected.")
                print("Recommended action: Check running processes.")

            elif "Disk" in alarm_name:
                print("Issue: High disk usage detected.")
                print("Recommended action: Identify large files.")

            else:
                print("Unknown alarm. Manual investigation required.")

        print(
            "Execution Time:",
            datetime.now(timezone.utc).isoformat()
        )

        return {
            "statusCode": 200,
            "body": json.dumps("Alert processed successfully")
        }

    except Exception as error:
        print("Error:", str(error))
        raise
