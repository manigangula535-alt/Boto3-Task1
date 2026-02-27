import boto3
s3_client=boto3.client('s3',region_name='us-east-1')
#list objects(files)
response=s3_client.list_objects_v2(Bucket='abc-222-cd')
if 'Contents' in response:
    for obj in response['Contents']:
        print(obj['Key'])
else:
    print("No Objects found in this bucket")