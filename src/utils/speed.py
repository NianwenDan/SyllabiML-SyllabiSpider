import random, time, sys
from utils.my_logger import log
from config import configuration

class Speed:
    def __init__(self):
        self._level = 'medium'

        # Let's override the scrape speed if it's set in the config file
        user_scrape_speed = configuration.get_config('APP CONFIG', 'ScrapeSpeed', False)
        if user_scrape_speed:
            user_scrape_speed = user_scrape_speed.lower()
            if user_scrape_speed == 'extra fast':
                self._warn_user()
                self._level = 'extra fast'
            elif user_scrape_speed == 'fast':
                self._level = 'fast'
            elif user_scrape_speed == 'medium':
                self._level = 'medium'
            elif user_scrape_speed == 'slow':
                self._level = 'slow'
            elif user_scrape_speed == 'extra slow':
                self._level = 'extra slow'

        log.warning(f'Scraping Speed level set to {self._level}')
    
    def _warn_user(self):
        log.critical("Warning: 'Extra Fast' scraping speed increases the risk of being blocked.")
        log.critical("Press Enter to continue, or Ctrl+C to cancel.")
        input()  # Wait for user confirmation
    
    def get_wait_time(self, user_level_set = None) -> float:
        level = self._level
        if user_level_set:
            level = user_level_set
        if level == 'extra fast':
            return random.uniform(1, 4)  # Extra fast, but risky
        elif level == 'fast':
            return random.uniform(2, 8)
        elif level == 'medium':
            return random.uniform(7, 15)  # Increased wait times
        elif level == 'slow':
            return random.uniform(15, 25)
        elif level == 'extra slow':
            return random.uniform(25, 40)
        else:
            log.error(f"Invalid scraping speed level: {level}, Please reset!")
            sys.exit(1)
        
    def wait(self, user_level_set = None) -> None:
        wait_time = self.get_wait_time(user_level_set=user_level_set)
        log.info(f'Waiting for {wait_time:.2f} seconds for the next operation')
        time.sleep(wait_time)
        
lets_wait = Speed().wait