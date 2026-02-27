import boto3
s3_client=boto3.client('s3',region_name='us-east-1')
# create bucket
s3_client.create_bucket(Bucket='abc-222-cd')
s3_client.create_bucket(Bucket='vyshu-tc-05-bucket')
print("Buckets are created Successfully")
