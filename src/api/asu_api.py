from utils.my_logger import log
from typing import Dict, List, Optional, Any
from utils.speed import lets_wait
import requests

class AsuApi:
    def __init__(self):
        self._api_endpoint = 'https://eadvs-cscc-catalog-api.apps.asu.edu'

    def _send_request(self, url: str, method: str = 'GET', headers: Optional[Dict[str, str]] = None, 
                 params: Optional[Dict[str, Any]] = None, data: Optional[Dict[str, Any]] = None, 
                 json: Optional[Dict[str, Any]] = None) -> Optional[requests.Response]:
        """
        Makes an HTTP request using the requests library.

        @param url (str): The request URL.
        @param method (str): The HTTP method (e.g., 'GET', 'POST', 'PUT', 'DELETE'). Default is 'GET'.
        @param headers (Optional[Dict[str, str]]): The request headers. Default is None. If provided, will override the default headers.
        @param params (Optional[Dict[str, Any]]): The query parameters for GET requests. Default is None.
        @param data (Optional[Dict[str, Any]]): The form data for POST requests. Default is None.
        @param json (Optional[Dict[str, Any]]): The JSON payload for POST requests. Default is None.


        @return Optional[requests.Response]: The response from the server, or None if an error occurred.
        """
        if headers is None:
            headers = {
                'accept': '*/*',
                'accept-language': 'en-US,en;q=0.9',
                'authorization': 'Bearer null',
                'cache-control': 'no-cache',
                'origin': 'https://catalog.apps.asu.edu',
                'pragma': 'no-cache',
                'priority': 'u=1, i',
                'referer': 'https://catalog.apps.asu.edu/',
                'sec-ch-ua': '"Not)A;Brand";v="99", "Microsoft Edge";v="127", "Chromium";v="127"',
                'sec-ch-ua-mobile': '?0',
                'sec-ch-ua-platform': '"Windows"',
                'sec-fetch-dest': 'empty',
                'sec-fetch-mode': 'cors',
                'sec-fetch-site': 'same-site',
                'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0',
            }

        try:
            log.debug(f'Sending {method} request to {url}')
            log.debug(f'Requested headers: {headers}')
            log.debug(f'Requested params: {params}')
            log.debug(f'Requested data: {data}')
            log.debug(f'Requested json: {json}')
            response = requests.request(method=method, 
                                        url=url, 
                                        headers=headers, 
                                        params=params, 
                                        data=data, 
                                        json=json)
            log.debug(f'Responsed code: {response.status_code}')
            response.raise_for_status()  # Raises a HTTPError if the HTTP request returned an unsuccessful status code
            log.debug(f'Responsed headers: {response.headers}')
            if response.content:  # Check if the response body is not empty
                log.debug(f'Responsed content: {response.text}')
                return response
            else:
                log.error('Responsed content is empty')
        except (requests.exceptions.HTTPError, requests.exceptions.RequestException) as e:
            log.error(f"An error occurred for sended {method} request to {url}: {e}")
        except ValueError:
            log.error("An error occurred while parsing the response JSON data")
        return None


    def get_terms(self) -> Dict[str, List[Dict[str, str]]]:
        '''
        Get the list of terms
        '''
        lets_wait(user_level_set='extra fast') # Wait before sending the request, speed level set to 'extra fast', special API does not need follow user's setting
        log.info('Fetching all possible terms...')
        api = f'{self._api_endpoint}/catalog-microservices/api/v1/search/terms'
        response = self._send_request(url = api)
        try:
            data = response.json()
            return data
        except (ValueError, AttributeError):
            log.error("An error occurred while parsing the response JSON data")
        return None

    def get_subjects(self, term : str, sl : str = 'Y') -> List[Dict[str, str]]:
        '''
        Get the list of subjects

        @param term: The term code
        @param sl: I don't know what this is, leave it as 'y' now
        '''
        lets_wait(user_level_set='extra fast') # Wait before sending the request, speed level set to 'extra fast', special API does not need follow user's setting
        log.info(f'Fetching all possible subject for term {term}...')
        api = f'{self._api_endpoint}/catalog-microservices/api/v1/search/subjects'
        params = {
            'term': term,
            'sl': sl
        }
        response = self._send_request(url=api, params=params)
        try:
            data = response.json()
            return data
        except (ValueError, AttributeError):
            log.error("An error occurred while parsing the response JSON data")
        return None
    
    def get_classes_list(self, term : str, subject : str, catalogNbr : str, searchType : str = 'all', promod : str = 'F',
                         honors : str = 'F', campusOrOnlineSelection : str = 'A', refine : str = 'Y', scrollId : str = None):
        lets_wait() # Wait before sending the request, speed level follow user's setting
        log.info(f'Fetching class lists for term {term}, subject {subject}, catalogNbr {catalogNbr}...')
        api = f'{self._api_endpoint}/catalog-microservices/api/v1/search/classes'
        params = {
            'refine' : refine,
            'campusOrOnlineSelection' : campusOrOnlineSelection,
            'catalogNbr' : str(catalogNbr),
            'honors' : honors,
            'promod' : promod,
            'searchType' : searchType,
            'subject' : subject,
            'term' : term
        }
        # If scrollId is provided, add it to the params. This is used for pagination
        if scrollId:
            params['scrollId'] = scrollId

        response = self._send_request(url=api, params=params)
        try:
            data = response.json()
            return data
        except (ValueError, AttributeError):
            log.error("An error occurred while parsing the response JSON data")
        return None
    
    def get_course_detail(self, term : str, subject : str, catalogNbr : str, campusOrOnlineSelection : str = 'A', refine : str = 'Y'):
        lets_wait() # Wait before sending the request, speed level follow user's setting
        log.info(f'Fetching course details for term {term}, subject {subject}, catalogNbr {catalogNbr}...')
        api = f'{self._api_endpoint}/catalog-microservices/api/v1/search/courses'
        params = {
            'refine' : refine,
            'campusOrOnlineSelection' : campusOrOnlineSelection,
            'catalogNbr' : str(catalogNbr),
            'subject' : subject,
            'term' : term
        }
        response = self._send_request(url=api, params=params)
        try:
            data = response.json()
            return data
        except (ValueError, AttributeError):
            log.error("An error occurred while parsing the response JSON data")
        return None
    
    def get_syllabus(self, term : str, classNbr : str):
        lets_wait() # Wait before sending the request, speed level follow user's setting
        log.info(f'Fetching syllbus external url for term {term}, classNbr {classNbr}...')
        # This is a different API endpoint
        api = f'https://webapp4.asu.edu/bookstore/viewsyllabus/{term}/{classNbr}'
        # Not technically an API, simulating a browser request without cookies
        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'en-US,en;q=0.9',
            'cache-control': 'no-cache',
            'pragma': 'no-cache',
            'priority': 'u=0, i',
            'sec-ch-ua': '"Not)A;Brand";v="99", "Microsoft Edge";v="127", "Chromium";v="127"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'none',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0',
        }
        response = self._send_request(url=api, headers=headers)
        return response.content