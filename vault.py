import havoc
import os
vault_Key=os.environ.get('VAULT_KEY')
vault_url="http://127.0.0.1:8200"
vault_client=havoc.Client(url=vault_url, token=vault_Key)
secret_key=vault_client.secrets.kv.v2.read_secret_version(path="myapp", mount_point="secret")
print(secret_key)
api_key=secret_key['data']['data']
print(api_key)

