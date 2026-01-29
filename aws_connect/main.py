'''
    Authors: Bwent, Sloth
    Date: 11/14/2025
    Description: Module to authenticate an IAM user with MFA to AWS to run boto3 scripts.
'''

from boto3 import Session

from enum import Enum, auto
from typing import Any


class Resource(Enum):
    CLIENT = auto()
    RESOURCE = auto()
    BOTH = auto()


def _get_auth_obj(session: Session, service_name: str, credentials: dict[str, str], client: bool = True) -> Any:
    '''
    Gets the auth object back from boto3.

    Args:
        session (Session): boto3 session.
        service_name (str): Name of the AWS service to connect to.
        credentials (dict[str, str]): Credential dictionary of AWS connection attributes.
        client (bool): If the connection type is a client type or not.

    Returns:
        Any: boto3.client or boto3.resource type.
    '''

    if client:
        return session.client(service_name, **credentials)  # type: ignore

    return session.resource(service_name, **credentials)  # type: ignore


def connect_aws(service_name: str, mfa_code: str | None = None, returns: Resource = Resource.CLIENT) -> Any:
    '''
    Establishes a connection with an IAM user to a specified AWS service.

    Args:
        service_name (str): Name of the AWS service to connect to.
        mfa_code (str | None): MFA code of the user's MFA device.
        returns (Resource): Enum value of any of the three objects [Resource.CLIENT, Resource.RESOURCE, Resource.BOTH].

    Returns:
        Any: boto3.client, boto3.resource or both for the specified service as determined by the user.
    '''

    if mfa_code is None:
        mfa_code = input('Enter your AWS MFA code: ')

    if not isinstance(returns, Resource):
        raise TypeError(f'You provided a {type(returns)} object instead of a Resource type object. Input a Resource type class object from this module')

    session = Session()
    mfa_serial = session._session.full_config['profiles']['default']['mfa_serial']

    sts = session.client('sts')
    auth_response: dict[str, str] = sts.get_session_token(SerialNumber=mfa_serial,TokenCode=mfa_code)['Credentials']
    credentials: dict[str, str] = {
        'aws_session_token': auth_response['SessionToken'],
        'aws_secret_access_key': auth_response['SecretAccessKey'],
        'aws_access_key_id': auth_response['AccessKeyId']
    }

    match returns:
        case Resource.CLIENT:
            return _get_auth_obj(session, service_name, credentials)
        case Resource.RESOURCE:
            return _get_auth_obj(session, service_name, credentials, False)
        case Resource.BOTH:
            return _get_auth_obj(session, service_name, credentials), _get_auth_obj(session, service_name, credentials, False)
