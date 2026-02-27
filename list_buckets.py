import boto3
# create  s3 client
s3_client=boto3.client('s3',region_name='us-east-1')
response=s3_client.list_buckets()
if response ['Buckets']:
    print("Buckets in s3:")
    for bucket in response['Buckets']:
        print(bucket['Name'])
else:
    print("No Buckets in S3")

