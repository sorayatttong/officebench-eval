# -*- coding: utf-8 -*-
"""Web框架 + 网络请求：flask, requests"""
import flask
import requests

# flask 导入验证
print("flask version:", flask.__version__)

# requests 示例
resp = requests.get("https://httpbin.org/get")
print("requests status:", resp.status_code)