from hdfs import InsecureClient

class HadoopOperation:
    def __init__(self, url, usr):
        try:
            self.client = InsecureClient(url=url, user=usr)
            print("Connected to HDFS successfully")
        except Exception as e:
            print("Error connecting to HDFS:", e)
            self.client = None

    def ListDir(self,path):
        ls = self.client.list(path)
        print(ls)
        return ls
    
    def walk(self):
        for root, dirs, files in self.client.walk("/"):
            print("Current Path:", root)
            print("Directories:", dirs)
            print("Files:", files)
            print("-------------")
    
    def UploadFile(self, hdfs_dir="/user/Evaan/jsondata", local_path="data/Database.json"):
        try:
            print(self.client.status(hdfs_dir, strict=False))
            if not self.client.status(hdfs_dir, strict=False):
                print("Directory does not exist. Creating...")
                self.client.makedirs(hdfs_dir)
            self.client.upload(
                hdfs_path=hdfs_dir,
                local_path=local_path
            )
            print("File uploaded successfully!")
        except Exception as e:
            print("Upload failed:", e)

r = HadoopOperation("http://hadoop-master:9870","root")
r.UploadFile("/user/Evaan/csvdata","data/air_quality_data2.csv")