import os
import requests
import logging
import time
from multiprocessing import cpu_count, Pool

#make ready of urls
#decide folder to download images
#to direct path for download images we need to specify in "mkdir" of "os" module  
# if we mark "exit_ok=True" then , folder will be created if not there if already folder exit it wont show any error , if we mark as false then it will throw error if already folder exists
# write a function to download images: params (url and index)
# requests module we need to import , from request module we will have get method , in get method we will provide url and timeout session time 10 seconds
# response.raise_for_status() gives us the status code based on status code success of fail it will respond , if it is failed code then it will throw error message in except block or else it will keep silent


IMAGE_URLS = [
    "https://picsum.photos/200/300",
    "https://picsum.photos/300/300",
    "https://picsum.photos/400/300",
    "https://picsum.photos/500/300",
    "https://picsum.photos/600/300",
]

DOWNLOAD_FOLDER = "downloaded_images"

os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

def download_image(url , index):
    try:
        response = requests.get(url,timeout=10)
        response.raise_for_status()
        file_path = os.path.join(DOWNLOAD_FOLDER, f"IMAGE_{index}.jpg")
        with open(file_path, "wb") as file:
            file.write(response.content)
        
        return f"Downloaded {file_path}"

    except Exception as e:
        logging.exception(f"failed : {url} | {e}")

def main():
    start_time = time.time()
    end_time = time.time()
    
    tasks = [ (url,idx) for idx,url in enumerate(IMAGE_URLS, start=1)]

    with Pool(processes=min(cpu_count(),len(tasks))) as pool:
              results = pool.starmap(download_image,tasks)
    
    for result in results:
        print(result)

    end_time = time.time()
    print("\n🎉 All images downloaded successfully!")
    print(f"⏱️ Time taken: {end_time - start_time:.2f} seconds")


if __name__ == "__main__":
    main()