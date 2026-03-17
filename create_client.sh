#!/bin/sh
#    Proprietary and Confidential
#
#    This source code is the property of:
#
#     Robert Krimper (c) 2026
#
#     https://www.krimper.com
#
#    Author:         Robert Krimper, https://www.linkedin.com/in/robert-krimper
#    Modified by:    
#    Module:         create_client.sh
#    Description:    Creates a zip file of a working gRPC client for Python.
#                    This will be labeled with the current version of jarvis code.
#
#

ZIP_DIR=jarvis-python-client

# Copy all the required files and directories in order to run the Python Client
rm -rf jarvis-client-version_number-python.zip
rm -rf $ZIP_DIR
mkdir -p $ZIP_DIR

# Copy the client README.md
cp client_README.md $ZIP_DIR/README.md

# Copy essential client single files
cp requirements.txt $ZIP_DIR/requirements.txt
cp jarvis_client.py $ZIP_DIR/jarvis_client.py


cp -R pb $ZIP_DIR/pb
cp -R google $ZIP_DIR/google


# zip the client up
zip -r jarvis-client-version_number-python.zip jarvis-python-client