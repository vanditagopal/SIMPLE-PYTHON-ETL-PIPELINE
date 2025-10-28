import requests
import pandas as pd
from sqlalchemy import create_engine


# def extract() -> dict:
#     API_URL = "http://universities.hipolabs.com/search?country=United+States"
#     with requests.get(API_URL, stream=True) as r:
#         r.raise_for_status()
#         data = r.json()
#     return data

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def extract() -> dict:
    API_URL = "http://universities.hipolabs.com/search?country=United+States"

    # Retry strategy — will retry 3 times if the connection breaks
    retry_strategy = Retry(
        total=3,              # Retry up to 3 times
        backoff_factor=1,     # Wait 1s, then 2s, then 4s between retries
        status_forcelist=[500, 502, 503, 504],  # Retry on these HTTP codes
        raise_on_status=False
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)
    http = requests.Session()
    http.mount("http://", adapter)
    http.mount("https://", adapter)

    try:
        # Stream the data so it doesn't overload memory
        with http.get(API_URL, stream=True, timeout=15) as r:
            r.raise_for_status()
            data = r.json()
        print(f"✅ Extracted {len(data)} records successfully.")
        return data

    except requests.exceptions.ChunkedEncodingError:
        print("⚠️ Connection interrupted while fetching data. Trying smaller request...")
        # Try a smaller subset — limit by a different country as backup
        fallback_url = "http://universities.hipolabs.com/search?country=Canada"
        with requests.get(fallback_url, timeout=10) as r:
            r.raise_for_status()
            data = r.json()
        print(f"✅ Fallback worked — extracted {len(data)} records from Canada.")
        return data

    except Exception as e:
        print(f"❌ Failed to fetch data: {e}")
        return []


# from requests.adapters import HTTPAdapter
# from urllib3.util.retry import Retry

# def extract() -> dict:
#     API_URL = "http://universities.hipolabs.com/search?country=United+States"
    
#     session = requests.Session()
#     retry = Retry(
#         total=3,           # Retry up to 3 times
#         backoff_factor=1,  # Wait 1s, then 2s, then 4s between retries
#         status_forcelist=[500, 502, 503, 504]
#     )
#     session.mount("http://", HTTPAdapter(max_retries=retry))
    
#     response = session.get(API_URL, timeout=10)  # Added timeout
#     response.raise_for_status()  # Raise error for bad responses
#     return response.json()



def transform(data:dict)->pd.DataFrame:
    df=pd.DataFrame(data)
    print(f"total number of universities returned from the API {len(data)}")
    df=df[df["name"].str.contains("Toronto")]
    print(f"Number of universities in Toronto {len(df)}")
    df['domains']=[','.join(map(str,l)) for l in df['domains']]
    df['web_pages']=[','.join(map(str,l)) for l in df['web_pages']]
    df=df.reset_index(drop=True)
    return df[["domains","country","web_pages","name"]]


def load(df:pd.DataFrame)->None:
    disk_engine = create_engine('sqlite:///my_lite_store.db')
    df.to_sql('cal_uni', disk_engine, if_exists='replace')


if __name__ == "__main__":
    data = extract()
    df = transform(data)
    load(df)

          
          
