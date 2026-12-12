from files import read_file
from filesdisplay import write_file

def main():
    iamge_data = read_file("image.jpg")
    write_file("new_image.jpg", iamge_data)


if __name__== "__main__":
    main()