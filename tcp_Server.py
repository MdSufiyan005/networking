
"""
socket.AF_INET - for IPv4
socket.AF_INET6 - for IPv6

socket.SOCK_STREAM - for TCP 
socket.SOCK_DGRAM - for UDP

"""
import socket
import json
import time
import concurrent.futures
import logging

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s [%(levelname)s] %(message)s")

def build_response(status,body):
    body_byte = body.encode()
    return ( 
    f"HTTP/1.1 {status} \r\n"
    "Content-Type: Text/plain\r\n"
    f"Content-Length: {len(body_byte)}\r\n"
    "\r\n"
    ).encode() + body_byte

def do(server_obj,addr):
    logging.info(f"accestedd connecction from {addr}")
    with server_obj:
        try:
            request = server_obj.recv(1024).decode()
            if not request:
                logging.warning(f"empty request from {addr}")
                return
            
            header,content = request.split("\r\n\r\n",1)
            content = json.loads(content)
            value = content.get("name","guest")
            body = f"hello from create_server \nhow are you {value}"
            time.sleep(10)  

            response = build_response("200 ok",body)
            
            server_obj.sendall(response)
            logging.info(f"200 ok sent to {addr}")

        except (ValueError,json.JSONDecodeError) as e:
            logging.warning(f"bad reqquest from {addr}")
            server_obj.sendall(build_response("404 bad request","invalid request"))

        except Exception:
            logging.exception(f"unexpected error handling {addr}")
            server_obj.sendall(build_response("500 internal error","server error"))

if __name__ == "__main__":
    
    with socket.create_server(address=("localhost",8000)) as server:
        logging.info("server listening on localhost:8000......")
        with concurrent.futures.ThreadPoolExecutor(3) as executor:
            while True:        
                server_obj,addr = server.accept()
                # threading.Thread(target=do,args=server_obj)
                executor.submit(do,server_obj,addr)   

    
