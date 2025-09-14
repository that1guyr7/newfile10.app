import cv2

video = cv2.VideoCapture("Assets/video1.mp4")

car_cascade = cv2.CascadeClassifier('Assets/cars.xml')

while True:
    ret,img = video.read()
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    cars = car_cascade.detectMultiScale(gray,1.01,1)

    for (x,y,w,h) in cars:
        cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)
    cv2.imshow("bobby7++",img)
    k = cv2.waitKey(10)
    if k == 27:
        break