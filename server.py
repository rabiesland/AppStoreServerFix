#!/usr/bin/env python3
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.
from datetime import datetime
from http import HTTPStatus
import base64
import requests
import gzip
import socketserver
import threading
import platform
import time
import re
import os

port = 80

bag = b""
bagFetched = "never"

serverName = "AppStoreWebFix/1.0 (JankyWebServer/4.1) Python/"+platform.python_version()
favicon = base64.b64decode("AAABAAIAEBAAAAEAGABoAwAAJgAAACAgAAABABgAqAwAAI4DAAAoAAAAEAAAACAAAAABABgAAAAAAAAAAAATCwAAEwsAAAAAAAAAAAAAmZmZmZmZmZmZmZmZmZmZmJiYl5eXmJiYmZmZmJiYl5eXmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZlpaWm5ubn5+fl5eXlJSUnZ2dn5+fl5eXmJiYmZmZmZmZmZmZmZmZmZmZmZmZlpaWpqam6urq+fn53t7e0tLS8PDw+fn5xsbGlZWVmZmZmZmZmZmZmZmZmZmZmJiYmZmZ5eXl/////////////////////////f39sbGxlZWVmZmZmZmZmZmZmZmZlJSUvb29////////////////////////////////6OjomZmZmJiYmZmZmZmZmJiYmJiY4uLi////////////////////////////////4ODgmpqamJiYmZmZmZmZl5eXoaGh+Pj4////////////////////////////6enpmpqal5eXmZmZmZmZmZmZl5eXpaWl+/v7////////////////////////////xcXFkZGRmZmZmZmZmZmZmZmZl5eXo6Oj+/v7////////////////////////////y8vLkpKSmZmZmZmZmZmZmZmZmJiYmZmZ5+fn////////////////////////////9fX1q6url5eXmZmZmZmZmZmZmZmZlZWVsLCw9fX1////////+/v79fX1////////////ycnJlZWVmZmZmZmZmZmZmZmZmZmZlZWVpqamyMjIyMjItra20tLSzc3NysrKubm5mZmZmJiYmZmZmZmZmZmZmZmZmZmZmZmZlpaWkpKSj4+PoaGh/f395eXll5eXk5OTmJiYmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZlZWVy8vL////xsbGk5OTmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmJiYl5eXvr6+tbW1lZWVmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZmZlJSUlZWVmZmZmZmZmZmZmZmZmZmZAABycgAAPC8AAHk+AAAJPAAAcmEAAAoJAAA8ZAAAdD4AAAkJAABrZQAAY28AAGFwAABlLgAAaW4AAFBhAABGbygAAAAgAAAAQAAAAAEAGAAAAAAAAAAAABMLAAATCwAAAAAAAAAAAACampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqamprHx8f6+vr////6+vrT09O0tLSgoKC0tLTa2tr////////6+vrAwMCampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqamprHx8f////////////////////////////////////////////////////AwMCampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampq0tLT////////////////////////////////////////////////////////6+vqnp6eampqampqampqampqampqampqampqampqampqampqampqampqampqampqamprz8/P////////////////////////////////////////////////////////////m5uaampqampqampqampqampqampqampqampqampqampqampqampqampqamprNzc3///////////////////////////////////////////////////////////////////+0tLSampqampqampqampqampqampqampqampqampqampqampqampqamprz8/P////////////////////////////////////////////////////////////////////m5uaampqampqampqampqampqampqampqampqampqampqampqampq6urr///////////////////////////////////////////////////////////////////////////+ampqampqampqampqampqampqampqampqampqampqampqampra2tr////////////////////////////////////////////////////////////////////t7e2np6eampqampqampqampqampqampqampqampqampqampqampqenp709PT////////////////////////////////////////////////////////////////z8/OgoKCampqampqampqampqampqampqampqampqampqampqampqampqjo6P////////////////////////////////////////////////////////////////////AwMCampqampqampqampqampqampqampqampqampqampqampqampqampqkpKT///////////////////////////////////////////////////////////////////+ampqampqampqampqampqampqampqampqampqampqampqampqampqampqkpKT////////////////////////////////////////////////////////////////m5uaampqampqampqampqampqampqampqampqampqampqampqampqampqampqkpKT////////////////////////////////////////////////////////////////z8/OampqampqampqampqampqampqampqampqampqampqampqampqampqampqgoKD///////////////////////////////////////////////////////////////////+np6eampqampqampqampqampqampqampqampqampqampqampqampqampqamprm5ub////////////////////////////////////////////////////////////////g4OCampqampqampqampqampqampqampqampqampqampqampqampqampqamprAwMD////////////////////////////////////////////////////////////////////AwMCampqampqampqampqampqampqampqampqampqampqampqampqampqamprm5ub////////////////////////////////////////////////////////////////////AwMCampqampqampqampqampqampqampqampqampqampqampqampqampqgoKDt7e3////////////////////////////////////////////////////////////a2tqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqamprAwMDt7e3////////z8/PHx8enp6egoKDAwMDg4OD////////////t7e3AwMCampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampq0tLT6+vrg4OCtra2ampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqtra3////////////AwMCampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqamprz8/P///////////+np6eampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqamprAwMD////////////a2tqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampra2tr////////6+vqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqamprAwMDz8/P///+ampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampqampoAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA==")

workingCert = "<data>MIIDRjCCAi6gAwIBAgIBBDANBgkqhkiG9w0BAQUFADB+MRMwEQYDVQQKEwpBcHBsZSBJbmMuMRUwEwYDVQQLEwxpVHVuZXMgU3RvcmUxGjAYBgNVBAMTEWlUdW5lcyBTdG9yZSBSb290MQswCQYDVQQGEwJVUzETMBEGA1UECBMKQ2FsaWZvcm5pYTESMBAGA1UEBxMJQ3VwZXJ0aW5vMB4XDTEzMDUzMTAyMTAxNVoXDTE4MDUzMDAyMTAxNVowgYExEzARBgNVBAoTCkFwcGxlIEluYy4xFTATBgNVBAsTDGlUdW5lcyBTdG9yZTEdMBsGA1UEAxMUaVR1bmVzIFN0b3JlIFVSTCBCYWcxCzAJBgNVBAYTAlVTMRMwEQYDVQQIEwpDYWxpZm9ybmlhMRIwEAYDVQQHEwlDdXBlcnRpbm8wgZ8wDQYJKoZIhvcNAQEBBQADgY0AMIGJAoGBAKXjMEPJ9vviPcCti/L1X/7mvv8l09B6xEh+R6sHi78kpO2Yan5hujq3AaCADngFMgMf4EabroGlpzZq8ZrZ39l/9wSCYP5pWsqtvlsUWfBRcZBMSluq46CkraiRAKimFdQkHpRDY/xvj7ssklGT/d6ErJ9T4xTcP7O/rymAy2OfAgMBAAGjTzBNMB0GA1UdDgQWBBT0yZ9Y7+LfAwy/x0tierNMO/1O1jAfBgNVHSMEGDAWgBSw2uF/qItKaoFdDKGEVkYeau/lzzALBgNVHQ8EBAMCB4AwDQYJKoZIhvcNAQEFBQADggEBAFRXv/OQVGq6Pc2epJG9oz6+3ZaK2AyhlaXdymMu2ExDSwU9vIHmrsZl5bycNWeyVKpJJNFbzDwonTBnfriG+R/GURK48TT9/EGEJolb9nJUkQ7botMkfd7leyU8wbURggRjx6jlVmC4DZlbVtX0QT43sxmhllVgU+2PYtbxwtm1Px7lKJlicuzuJUdxTJ08LWQAdjwsoQfOVtkj6sRbQOB2Lj2bkwyRWtKNgdlcTk08y76Mo/phaRM7EktzX7qWm6WpyaFT/AFozOiEXXzp5oLUHh/Bf3m7ImJBDubbott1dDNlFRcSjgrg2kz4ru/asmTidrVF4H5gBeyIQ67+ktM=</data>"

def sanitizeUrl(dirtyUrl):
    dirtyUrl = re.sub("[^A-Za-z0-9\\/\\.\\-_]+","",dirtyUrl.split("?")[0])
    newUrl = ""
    parts = re.findall("[^/]+",dirtyUrl)
    result = []
    for part in parts:
        if part == ".." and len(result) > 0:
           result.pop(len(result)-1)
        elif part != ".." and part != ".":
             result.append(part)
    for part in result:
        newUrl = newUrl+"/"+part
    return newUrl
def encode(string):
    return string.encode('iso-8859-1')
def parseHeaders(reqString):
    newReq = reqString.decode('iso-8859-1')
    headers = newReq.split('\r\n')
    returnHeaders = {}
    headers.pop(0)
    for i in headers:
        new = i.lower().split(':',1)
        returnHeaders[new[0]] = new[1]
    return returnHeaders
class JankyWebServer(socketserver.BaseRequestHandler):
    reqHeaders = {}
    respHeaders = {}
    def addHeader(self,header1,header2):
        self.respHeaders[encode(header1)] = encode(header2)
    def sendResponse(self,content,contentType="text/raw",status=HTTPStatus.OK, modifiedDate=None):
        header = b""
        header = header+b"HTTP/1.1 "+encode(str(status.value)+" "+status.phrase)+b"\r\n"
        self.addHeader("Date",datetime.now().strftime("%a, %d %b %Y %X %Z"))
        self.addHeader("Server",serverName)
        self.addHeader("Content-Type",contentType)
        self.addHeader("Content-Encoding","gzip")
        content = gzip.compress(content)
        self.addHeader("Content-Length",str(len(content)))
        self.addHeader("Cache-Control","max-age=86400")
        self.addHeader("Connection","close")
        for key, value in self.respHeaders.items():
            header = header+key+b": "+value+b"\r\n"
        header = header+b"\r\n"
        self.request.send(header+content)
    def handle(self):
        ip = self.request.getpeername()[0]
        request = self.request.recv(8190).strip()
        isNewHttp = False
        if request != None and len(request) > 0:
            if request[0:3] == b"GET":
                req = request.split()
                self.reqHeaders = parseHeaders(request)
                path = "/"
                try:
                    if len(req) > 1:
                        path = req[1].decode('iso-8859-1')
                    if len(req) > 2:
                        isNewHttp = True
                    path = sanitizeUrl(path)
                    if isNewHttp:
                        if path == "/bag.xml":
                            if len(bag) == 0:
                                self.sendResponse(b"","text/raw",HTTPStatus.INTERNAL_SERVER_ERROR)
                            else:
                                self.sendResponse(bag,"text/xml;charset=utf-8",HTTPStatus.OK)
                                print(str(ip)+" GET "+path+" - sent bag.xml!")
                        elif path == "":
                            index = '<p>My source code is on github! <a href="https://github.com/rabiesland/AppStoreServerFix">link</a></p><p>bag.xml last fetched '+bagFetched+'</p>'
                            self.sendResponse(index.encode("utf-8"),"text/html;charset=utf-8",HTTPStatus.OK)
                        elif path == "/favicon.ico":
                            self.sendResponse(favicon,"image/x-icon",HTTPStatus.OK)
                        else:
                            self.sendResponse(b"","text/raw",HTTPStatus.BAD_REQUEST)
                            print(str(ip)+" GET "+path+" - Bad Request!")
                    else:
                        self.sendResponse(b"","text/raw",HTTPStatus.BAD_REQUEST)
                        print("HTTP 0.9 or non-HTTP request receibed!")
                except Exception as e:
                    print(e)
                    self.sendResponse(b"","text/raw",HTTPStatus.INTERNAL_SERVER_ERROR)
                    print(str(ip)+" GET "+path+" - Internal server error")
            else:
                print(str(ip)+" - Unsupported request type")
                self.addHeader("Allow","GET")
                self.sendResponse(b"",True,HTTPStatus.METHOD_NOT_ALLOWED)
        self.request.close()

def bagFetcher():
    global bag
    global bagFetched
    while True:
        r = requests.get("https://init.itunes.apple.com/bag.xml?ix=5") #pulled with mitmproxy from Snow Leopard
        if r.status_code == 200:
            dat = re.sub(r"<array>(.*)<\/array>","<array>\n"+workingCert+"\n</array>",r.text,flags=re.DOTALL)
            print("Bag fetched successfully! "+str(len(dat))+" bytes long!")
            bag = dat.encode('utf-8')
            bagFetched = datetime.now().strftime("%a, %d %b %Y %X %Z")
            time.sleep(3600)
        else:
            print("Failed to fetch bag!")
            time.sleep(300)

if __name__ == "__main__":
    x = threading.Thread(target=bagFetcher)
    x.start()
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("", port), JankyWebServer) as server:
        print("Server started on port "+str(port)+"!")
        server.serve_forever()
