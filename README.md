# Jarvis API gRPC Client Python Example

This example shows how to call the Jarvis API using Python. The Jarvis API is generated from the proto files

The code demonstrates a simple authenticate and business message call to your local environment.

## Technical Information

## Prerequisites
You should have Python 3.10 >.

## How to run the generator
Make sure you are on an Ubuntu environment, such as a vagrant VM, as described in the jarvis setup guide. Then, use pip to install all the required Python tools:

$ pip install -r requirements.txt

Once the required Python tools are setup, you can run the code generator by simply executing make:

```
make
```
NOTE: The generator expects that you have already checked out a fresh copy of jarvis alongside jarvis-python-client, Note that prep_protos.sh requires that you install our protoc-gen-stripper plugin.

## References
- https://grpc.io/docs/languages/python/basics/
- https://cloud.google.com/run/docs/authenticating/service-to-service#run-service-to-service-example-python
- https://hikingandcoding.wordpress.com/2022/01/19/securing-google-remote-procedure-calls-grpc-using-asynchronous-python/
- https://github.com/grpc/grpc/tree/master/examples/python/auth