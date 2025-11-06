import json
import boto3
import urllib3
from datetime import datetime
import os

# Initialize S3 client
s3 = boto3.client('s3')
bucket_name = os.getenv('S3_BUCKET_NAME','prueba')
bucket_path = os.getenv('S3_BUCKET_PATH','prueba')

def lambda_handler(event, context):
    
    try:
        # Send GET request
        response = s3.get_object(Bucket='clase4-demo-s3-data-eia', Key='info_usa.json')

        # Check for successful response
        if response != "":
            body_bytes = response['Body'].read()
            data = json.loads(body_bytes.decode('utf-8'))
            # Log the data (or process it as needed)
            # Generate a filename with timestamp
            timestamp = datetime.now().strftime('%Y-%m-%d')
            file_name = f"datos_response_{timestamp}.json"
            
            # Save data to S3
            s3.put_object(
                Bucket=f"{bucket_name}",
                Key=f"{bucket_path}{file_name}",
                Body=json.dumps(data)
            )
            
            # Return the data
            return {
                'statusCode': 200
            }
        else:
            return {
                'statusCode': 'Fallo',
                'body': f"Failed to fetch data: {data}"
            }
    except Exception as e:
        # Handle exceptions
        return {
            'statusCode': 500,
            'body': f"Error: {str(e)}"
        }