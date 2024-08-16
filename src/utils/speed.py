import random, time
from utils.my_logger import log

class Speed:
    def __init__(self, level : str = 'medium'):
        self._level = level
        log.warning(f'Scraping Speed level set to {level}')
    
    def get_wait_time(self) -> float:
        if self._level == 'fast':
            return random.uniform(2, 8)
        elif self._level == 'medium':
            return random.uniform(5, 13)
        elif self._level == 'slow':
            return random.uniform(10, 20)
        elif self._level == 'extra slow':
            return random.uniform(20, 30)
        
    def wait(self):
        wait_time = self.get_wait_time()
        log.info(f'Waiting for {wait_time:.2f} seconds for the next operation')
        time.sleep(wait_time)
        
lets_wait = Speed(level='fast').wait