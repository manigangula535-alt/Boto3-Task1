import boto3
s3_client=boto3.client('s3',region_name='us-east-1')
#download file
s3_client.download_file('abc-222-cd','file1.txt','hello.txt')
print(f"  file 'file1.txt' downloaded successfully as 'hello.txt'")