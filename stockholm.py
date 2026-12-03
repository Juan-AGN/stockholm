import sys
import os
import argparse
import math
import base64
import hashlib
import hmac
import re

def savecencryptedontent(route, content, key):
    with open(route, 'wb') as f:
        f.write(base64.b32encode(key))

def savecdecryptedontent(route, content, key):
    with open(route, 'wb') as f:
        f.write(base64.b32decode(key))

def getfilecontent(route):
    if os.path.isdir(route):
        raise Exception(f"{route} is a directory, not a file")

    with open(route, "r") as file:
        return file.read().strip()