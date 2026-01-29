# Use Case
This module has been created to facilitate authentication to AWS using MFA. 

# Requirements
1. Python
2. boto3
3. Git
4. AWS CLI (running aws configure will create C:\Users\YourUsername\.aws directory with config and credentials files). For further information please visit https://boto3.amazonaws.com/v1/documentation/api/latest/guide/quickstart.html#configuration
5. Proper setup of credentials file under .aws (ensure you have included mfa_serial under your Access and Secret Access keys). You will need to add mfa_serial = yourMFA_arn to your file underneath aws_secret_access_key. 

# How to Use
1. Import connect_aws (example: from connect_aws import connect_aws)
2. Syntax is var = connect_aws('TokenCode', 'AWS_Service')
    Example: s3 = connect_aws('TokenCode', 's3')
3. Once this has been ran, you will be authenticated to AWS and can do whatever work you need to do with the AWS Service.

# Changelog

## Ver. 1.1
### Change Implementer: Gianni DePaola

- Modified connect_aws so that it returns a tuple with the `client` and `resource` objects using the same credentials.
    - This enables use of boto3 APIs that require resource usage.

## Ver. 1.2
### Change Implementer: Nick Biacsi

- Modified connect_aws so that it returns only what you want with an Enum value provided by the module.