import time
import logging
import concurrent.futures
import threading

class Fakedatabase:
    def __init__(self):
        self.value = 0
        self._lock = threading.Lock()

    def update(self,name):
        logging.info("THread %s: starting update",name)
        logging.debug("thread : %s about to lock",name)
        with self._lock:
            logging.debug("the thread is locked : %s",name)
            local_copy = self.value
            local_copy += 1
            time.sleep(0.1)
            self.value = local_copy
            logging.info("thread %s. is about to release the lock",name)
        logging.debug("thread %s after release",name)


if __name__ == "__main__":
    format = "%(asctime)s : %(message)s"
    logging.basicConfig(format=format,level=logging.DEBUG,datefmt="%H:%M:%S")
    database = Fakedatabase()
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
        for index in range(3):
            executor.submit(database.update,index)
    logging.info("testing updated .ending value is %d",database.value)