import cv2
import numpy as np
import matplotlib.pyplot as plt

image=cv2.imread('example.jpg')
image_rgb= cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

image= cv2.imread('example.jpg')

def main():
    while True:
        print("Choose an option:")
        print("1. Display Regular Image")
        print("2. Display Grayscale Image")
        print("3. Display Cropped Region")
        print("4. Display Rotated Image")
        print("5. Display Brighter Image")
        print("6. Exit")

        choice= input("Enter your choice (1-6): ")

        if choice=='1':
            regular()
        elif choice=='2':
            grayscale()
        elif choice=='3':
            cropped()
        elif choice=='4':
            rotated()
        elif choice=='5':
            brightness()
        elif choice=='6':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

def regular():
    image_rgb=cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    plt.imshow(image_rgb)
    plt.title("RGB Image")
    plt.show()

def grayscale():    
    image_rgb=cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    plt.imshow(image_rgb, cmap='gray')
    plt.title("Grayscale Image")
    plt.show()

def cropped():
    cropped_image= image[100:300, 200:400]
    cropped_rgb=cv2.cvtColor(cropped_image, cv2.COLOR_BGR2RGB)
    plt.imshow(cropped_rgb)
    plt.title("Cropped Region")
    plt.show()

def rotated():
    (h, w)= image.shape[:2]
    center=(w//2, h//2)
    M= cv2.getRotationMatrix2D(center, 45, 1.0)
    rotated=cv2.warpAffine(image, M, (w, h))

    rotated_rgb= cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB)
    plt.imshow(rotated_rgb)
    plt.title("Rotated Image")
    plt.show()

def brightness(): 
    brightness_matrix= np.ones(image.shape, dtype="uint8")*50
    brighter=cv2.add(image, brightness_matrix)

    brighter_rgb=cv2.cvtColor(brighter, cv2.COLOR_BGR2RGB)
    plt.imshow(brighter_rgb)
    plt.title("Brighter Image")
    plt.show()


