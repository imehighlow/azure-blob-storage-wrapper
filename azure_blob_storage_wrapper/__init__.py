from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient
import os

class AzureBlobStorageWrapper:
    def __init__(self, account_name, container_name, credential=None, logger=None):
        self.account_name = account_name
        self.container_name = container_name
        self.account_url = f'https://{account_name}.blob.core.windows.net/'
        self.logger = logger
        
        try:
            if credential is None:
                credential = DefaultAzureCredential()
            
            self.blob_service_client = BlobServiceClient(
                self.account_url,
                credential=credential
            )
            
            self._ensure_container_exists()
            
        except Exception as e:
            if self.logger:
                self.logger.error(f"Failed to initialize Azure Blob Storage client: {e}")
            raise e

    def _ensure_container_exists(self):
        try:
            container_client = self.blob_service_client.get_container_client(self.container_name)
            if not container_client.exists():
                container_client.create_container()
                if self.logger:
                    self.logger.info(f"Container '{self.container_name}' created successfully")
        except Exception as e:
            if self.logger:
                self.logger.warning(f"Could not verify/create container: {e}")

    def upload(self, file_name, blob_name):
        if not os.path.exists(file_name):
            if self.logger:
                self.logger.error(f"Local file '{file_name}' does not exist")
            return False

        try:
            blob_client = self.blob_service_client.get_blob_client(
                container=self.container_name, 
                blob=blob_name
            )
            
            with open(file_name, "rb") as data:
                blob_client.upload_blob(data, overwrite=True)
            
            if self.logger:
                self.logger.info(f"Successfully uploaded '{file_name}' as '{blob_name}'")
            return True
            
        except Exception as e:
            if self.logger:
                self.logger.error(f"Failed to upload '{file_name}': {e}")
            return False

    def download(self, file_name, blob_name):
        try:
            blob_client = self.blob_service_client.get_blob_client(
                container=self.container_name, 
                blob=blob_name
            )
            
            dir_name = os.path.dirname(file_name)
            if dir_name:  # Only create directory if there is one
                os.makedirs(dir_name, exist_ok=True)
            
            with open(file_name, "wb") as download_file:
                download_stream = blob_client.download_blob()
                download_file.write(download_stream.readall())
            
            if self.logger:
                self.logger.info(f"Successfully downloaded '{blob_name}' to '{file_name}'")
            return True
            
        except Exception as e:
            if self.logger:
                self.logger.error(f"Failed to download '{blob_name}': {e}")
            return False

    def list(self):
        try:
            container_client = self.blob_service_client.get_container_client(self.container_name)
            blob_list = []
            
            for blob in container_client.list_blobs():
                blob_list.append(blob.name)
            
            if self.logger:
                self.logger.info(f"Found {len(blob_list)} blobs in container '{self.container_name}'")
            return blob_list
            
        except Exception as e:
            if self.logger:
                self.logger.error(f"Failed to list blobs: {e}")
            return []

    def delete(self, blob_name):
        try:
            blob_client = self.blob_service_client.get_blob_client(
                container=self.container_name, 
                blob=blob_name
            )
            
            blob_client.delete_blob()
            if self.logger:
                self.logger.info(f"Successfully deleted blob '{blob_name}'")
            return True
            
        except Exception as e:
            if self.logger:
                self.logger.error(f"Failed to delete blob '{blob_name}': {e}")
            return False

    def exists(self, blob_name):
        try:
            blob_client = self.blob_service_client.get_blob_client(
                container=self.container_name, 
                blob=blob_name
            )
            
            return blob_client.exists()
            
        except Exception as e:
            if self.logger:
                self.logger.error(f"Failed to check if blob '{blob_name}' exists: {e}")
            return False