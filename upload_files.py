import boto3
s3_client=boto3.client('s3',region_name='us-east-1')
#upload file to s3 using boto3
s3_client.upload_file('aws.txt','abc-222-cd','file1.txt')
print(f" file 'aws.txt' uploaded as 'file1.txt'")

