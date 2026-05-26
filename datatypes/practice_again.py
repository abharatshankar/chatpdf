# import os
# import time
# import logging
# import requests
# from multiprocessing import cpu_count , Pool



# IMAGE_URLS = [
#     "https://picsum.photos/200/300",
#     "https://picsum.photos/300/300",
#     "https://picsum.photos/400/300",
#     "https://picsum.photos/500/300",
#     "https://picsum.photos/600/300",
# ]

# DOWNLOAD_FOLDER = "downloaded_images"

# os.makedirs(DOWNLOAD_FOLDER , exist_ok=True)

# def download_image(url,index):
#     try:
#         response = requests.get(url,timeout=10)
#         response.raise_for_status()
#         file_path = os.path.join(DOWNLOAD_FOLDER,f"IMAGE_{index}.jpg")
#         with open(file_path,'wb') as file:
#             file.write(response.content)
#         return f"Downloaded {file_path}"
#     except Exception as e:
#         logging.debug(f"{e}")

# def main():
#     start_time = time.time()
#     end_time = time.time()
#     tasks = [(idx,url) for idx,url in enumerate(IMAGE_URLS,start=1)]
#     with Pool(processes=min(cpu_count(),len(IMAGE_URLS))) as pool:
#         results = pool.starmap(download_image,tasks)
#     for result in results:
#         print(result)

#     end_time = time.time()
#     print("\n🎉 All images downloaded successfully!")
#     print(f"⏱️ Time taken: {end_time - start_time:.2f} seconds")

# if __name__ == "__main__":
#     main()

import math

class Student:
    name = "Bharat"
    age = 36

    def registration(self):
        self.name = "Bharat shankar"
    
studentObj = Student()
print(studentObj.name)
print(Student.name)
        
class Person:
    def __init__(self,name):
        self._name = name
    
    @property
    def name(self):
        return self._name

person = Person("Karthik")
print(person.name)

class Circle:
    def __init__(self,radius):
        self.__radius = radius
    
    @property
    def radius(self):
        return self.__radius
    
    @property
    def area(self):
        return math.pi * self.__radius**2
    
circle = Circle(4)
print(circle.area)