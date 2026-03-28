#    Proprietary and Confidential
#
#   Unless required by applicable law or agreed to in writing, software
#   distributed under the License is distributed on an "AS IS" BASIS,
#   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#   See the License for the specific language governing permissions and
#   limitations under the License.
#
#    This source code is the property of:
#
#     Robert Krimper (c) 2026
#
#     https://www.krimper.com
#
#    Author:         Robert Krimper, https://www.linkedin.com/in/robert-krimper
#    Modified by:    
#    Module:         jarvis_client.py
#    Description:    Demonstrates a authenticate and business message Python call to a jarvis gRPC service
#                    
#

from __future__ import print_function

import logging
import os
import json
import requests

import grpc

import pb.common.common_pb2 as common_dot_common__pb2
import pb.security.security_pb2 as security_dot_security__pb2
import pb.security.security_pb2_grpc as security_dot_security__pb2_grpc
import pb.business.business_pb2 as business_dot_business__pb2
import pb.business.business_pb2_grpc as business_dot_business__pb2_grpc



def auth(stub):
    metadata = common_dot_common__pb2.RequestMeta(
        request_id="sec-auth-001"
    )
    req = security_dot_security__pb2.AuthenticateRequest(
        meta=metadata,
        subject_id="tony-stark",
        method=  security_dot_security__pb2.AUTH_METHOD_PASSCODE,
        credential_payload=b"tony-stark"
    )
    respToken=""
    try:
        response = stub.Authenticate(req)
    except grpc.RpcError as e:
        print("gRPC error code: " + e.code())
    else:
        if response.access_token is None:
            print("Authentication failed")
        else:
            respToken=response.access_token
            print("token  = " + respToken)
    return respToken

def send_message(stub, token):
    metadata = common_dot_common__pb2.RequestMeta(
        request_id="msg-001"
    )
    req = business_dot_business__pb2.SendMessageRequest(
        meta=metadata,
        recipients=["pepper-potts"],
        channel=business_dot_business__pb2.MESSAGE_CHANNEL_SECURE,
        subject="Urgent: Board meeting rescheduled",
		body="Please move the Q4 review to 1400 tomorrow.",
		encrypt=True,
    )   
    try:
        response = stub.SendMessage(req, metadata=(("authorization", "Bearer " + token),))
    except grpc.RpcError as e:
        print("gRPC error code: " + e.code())
    else:
        print("response  = " + response.message_id)
        print("delivered to  = " + response.delivered_to[0])



def run():
    # NOTE(gRPC Python Team): .close() is possible on a channel and should be
    # used in circumstances in which the with statement does not fit the needs
    # of the code.

    ## use the following code to load the google root certs if you want to use TLS with the gRPC service. 
    ## You will also need to set up the server to use TLS and have a valid certificate for the server hostname. 
    ## For testing purposes, you can generate a self-signed certificate and use it on the server and client. 
    ## Make sure to replace "localhost" with the actual hostname of the server in the certificate.
    # with open("google-root-cert.pem", 'rb') as fd:
    #     root_c = fd.read()
    # scc = grpc.ssl_channel_credentials(root_certificates=root_c)
    # tok = grpc.access_token_call_credentials(t)
    # ccc = grpc.composite_channel_credentials(scc, tok)
    token=""
    with grpc.insecure_channel("localhost:50051") as channel:
        stubAuth = security_dot_security__pb2_grpc.SecurityServiceStub(channel)
        print("----- Calling Jarvis API gRPC Service...Authenticate() -----")
        token=auth(stubAuth)
        if token != "":
            print("----- Calling Jarvis API gRPC Service...SendMessage() -----")
            stubBusiness = business_dot_business__pb2_grpc.BusinessOpsServiceStub(channel)
            send_message(stubBusiness, token)

if __name__ == "__main__":
    logging.basicConfig()
    run()