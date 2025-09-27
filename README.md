# Azure Blob Storage Wrapper

Minimal Python wrapper for Azure Blob Storage CRUD operations.

## Install

```bash
pip install git+https://github.com/imehighlow/azure-blob-storage-wrapper.git
```

## Setup

Authenticate with Azure:
```bash
az login
```

## Usage

```python
from azure_blob_storage_wrapper import AzureBlobStorageWrapper

storage = AzureBlobStorageWrapper('account_name', 'container_name')

storage.upload('local_file.txt', 'blob_name.txt')
storage.download('local_file.txt', 'blob_name.txt')
blobs = storage.list()
storage.delete('blob_name.txt')
exists = storage.exists('blob_name.txt')
```


## License

Unlicense
