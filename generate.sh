#!/bin/sh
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
#    Module:         generate.sh
#    Description:    Generates the Python API files from the proto files, these are needed for the go gRPC client
#

PROTO_DIR=proto
PROTO_REF_DIR=proto-ref
GOOGLE_PROTO_DIR=proto-ref/google


#create the Python proto references for the jarvis api
python3 -m grpc_tools.protoc -I $PROTO_DIR -I $GOOGLE_PROTO_DIR --python_out=. --pyi_out=. --grpc_python_out=. $PROTO_DIR/**/*.proto


# create the Python references for the google reference protos
python3 -m grpc_tools.protoc -I $PROTO_REF_DIR --python_out=.  --pyi_out=.  --grpc_python_out=.  $GOOGLE_PROTO_DIR/*/*.proto
