import boto3
import pandas as pd
from io import BytesIO, StringIO

s3 = boto3.client('s3')

def lambda_handler(event, context):
    # Get bucket and file info from the S3 event that triggered this
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    
    print(f"Processing file: s3://{bucket}/{key}")
    
    # Download the raw file into memory
    response = s3.get_object(Bucket=bucket, Key=key)
    raw_data = response['Body'].read()
    
    # Read into a DataFrame (adjust based on file type - CSV in this case)
    df = pd.read_csv(BytesIO(raw_data))
    print("Original shape:", df.shape)
    
    # 1. Remove cancelled orders
    df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]
    
    # 2. Remove negative or zero quantities
    df = df[df['Quantity'] > 0]
    
    # 3. Remove missing CustomerID
    df = df[df['CustomerID'].notnull()]
    
    # 4. Remove missing Description
    df = df[df['Description'].notnull()]
    
    # 5. Fix data types
    df['CustomerID'] = df['CustomerID'].astype(int)
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    
    # 6. Add derived columns
    df['Revenue'] = df['Quantity'] * df['UnitPrice']
    df['Year'] = df['InvoiceDate'].dt.year
    df['Month'] = df['InvoiceDate'].dt.month
    df['DayOfWeek'] = df['InvoiceDate'].dt.day_name()
    
    print("Final shape:", df.shape)
    
    # Write cleaned data back to S3 under processed/
    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)
    
    output_key = key.replace('raw/', 'processed/')
    s3.put_object(
        Bucket=bucket,
        Key=output_key,
        Body=csv_buffer.getvalue()
    )
    
    print(f"Saved cleaned file to: s3://{bucket}/{output_key}")
    
    return {
        'statusCode': 200,
        'body': f'Successfully processed {key} -> {output_key}'
    }