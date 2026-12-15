import json
import boto3

s3 = boto3.client('s3')

def lambda_handler(event, context):
    bucket_name = 'my-bucket-e20220337'
    object_key = 'index.html'
    
    try:
        response = s3.get_object(Bucket=bucket_name, Key=object_key)
        html_content = response['Body'].read().decode('utf-8')
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'text/html',
            },
            'body': html_content
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps(f"Error reading file from S3: {str(e)}")
        }