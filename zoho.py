import os
import requests

def read_records(service: str, resource: str, page: int = 1) -> dict:
    allowed={'books':{'invoices','contacts','items'},'crm':{'Leads','Deals'}}
    if service not in allowed or resource not in allowed[service] or page<1: raise ValueError('Invalid resource or page')
    region=os.getenv('ZOHO_REGION','in')
    if region not in {'in','com','eu','com.au','jp','ca','sa'}: raise ValueError('Unsupported region')
    token=os.environ[f'ZOHO_{service.upper()}_TOKEN']
    params={'page':page,'per_page':100}
    if service=='books':
        params['organization_id']=os.environ['ZOHO_ORGANIZATION_ID']
        path=f'books/v3/{resource}'
    else: path=f'crm/v8/{resource}'
    response=requests.get(f'https://www.zohoapis.{region}/{path}',headers={'Authorization':f'Zoho-oauthtoken {token}'},params=params,timeout=30,allow_redirects=False)
    if response.status_code==204: return {'data':[]}
    if response.status_code!=200: raise RuntimeError(f'Zoho request failed: HTTP {response.status_code}')
    return response.json()
