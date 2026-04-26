import boto3
from datetime import datetime

ce = boto3.client('ce')

def lambda_handler(event, context):

    today = datetime.utcnow().date()

    start_date = today.replace(day=1).strftime('%Y-%m-%d')
    end_date = today.strftime('%Y-%m-%d')

    response = ce.get_cost_and_usage(
        TimePeriod={
            'Start': start_date,
            'End': end_date
        },
        Granularity='MONTHLY',
        Metrics=['UnblendedCost'],
        Filter={
            "And": [
                {
                    "Tags": {
                        "Key": "project",
                        "Values": ["<PROJECT_NAME>"]
                    }
                },
                {
                    "Tags": {
                        "Key": "environment",
                        "Values": ["<ENVIRONMENT>"]
                    }
                }
            ]
        }
    )

    amount = float(
        response['ResultsByTime'][0]['Total']['UnblendedCost']['Amount']
    )

    return {
        "statusCode": 200,
        "message": "Cost fetched successfully",
        "cost": amount
    }