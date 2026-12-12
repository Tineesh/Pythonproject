with open("image.jpg", "rb") as image:
    image_data = image.read()



with open("new_image.jpg", "wb") as copy:
    print(copy.write(image_data))
    

