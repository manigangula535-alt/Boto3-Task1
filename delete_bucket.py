import boto3
s3_client=boto3.client('s3',region_name='us-east-1')
s3_client.delete_bucket(Bucket='vyshu-tc-05-bucket')
print("Bucket is deleted from s3 successfully")