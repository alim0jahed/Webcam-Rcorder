import cv2 as cv

video = cv.VideoCapture(0)

Fourcc = cv.VideoWriter_fourcc(*'XVID')
output =  cv.VideoWriter('Output/output.avi', Fourcc, 30.0, (640, 480))

while True:
    ret, frame = video.read()

    output.write(frame)

    cv.imshow('Live', frame)

    if cv.waitKey(1) & 0xFF == ord('a'):
        break

video.release()
output.release()
cv.destroyAllWindows()