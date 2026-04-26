import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):
    instance_id = "YOUR_INSTANCE_ID"

    ec2.reboot_instances(
        InstanceIds=[instance_id]
    )

    return {
        "statusCode": 200,
        "message": "EC2 instance reboot triggered"
    }